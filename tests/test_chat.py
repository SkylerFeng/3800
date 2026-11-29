import asyncio
import json

import httpx

from app.chat import TextChat
from app.config import Settings
from app.main import create_app


async def session(client):
    token = (await client.get('/api/navigation/session')).json()['token']
    result = await client.post('/api/assistant/session', headers={'X-Navigation-Token': token})
    return {'X-Assistant-Token': result.json()['token']}


async def test_chat_keeps_its_own_history_and_navigation_state(monkeypatch):
    config = Settings(web_access_password='chat-test-password', chat_provider='openai_compatible',
                      chat_api_base_url='https://example.test/v1', chat_api_model='text',
                      allow_external_chat=True)
    app = create_app(config)
    requests = []

    async def complete(request):
        body = json.loads(request.content)
        requests.append(body)
        assert 'tools' not in body and all(isinstance(m['content'], str) for m in body['messages'])
        return httpx.Response(200, json={'choices': [{'message': {'content': '这是一段测试对话。'}}]})

    answer = TextChat.answer

    async def with_transport(provider, messages):
        provider.transport = httpx.MockTransport(complete)
        return await answer(provider, messages)

    monkeypatch.setattr(TextChat, 'answer', with_transport)
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url='https://test',
                                 auth=('3800', 'chat-test-password')) as client:
        headers = {**await session(client), 'X-3800-Camera': 'phone'}

        async def turn(text, allowed=True):
            response = await client.post('/api/assistant/turn', headers=headers,
                                         json={'text': text, 'allow_chat': allowed})
            assert response.status_code == 200
            return response.json()

        assert '允许' in (await turn('你好', False))['reply']
        assert not requests
        assert '第1个' in (await turn('导航到图书馆'))['reply']
        assert '选' in (await turn('去'))['reply']
        assert not requests
        assert (await turn('解释一下什么是超声波？'))['kind'] == 'chat'
        assert 'snapshot_id' in await turn('杯子在哪')
        assert (await turn('再举个例子？'))['kind'] == 'chat'
        assert [m['role'] for m in requests[-1]['messages']] == ['system', 'user', 'assistant', 'user']
        assert all('图书馆' not in m['content'] and '杯子' not in m['content'] for m in requests[-1]['messages'])
        assert '确认出发' in (await turn('选第一个'))['reply']
        assert '导航已开始' in (await turn('确认出发'))['reply']
        headers = await session(client)
        await turn('聊聊月亮')
        assert len(requests[-1]['messages']) == 2


async def test_chat_can_be_cancelled_without_blocking_distance(monkeypatch):
    config = Settings(chat_provider='openai_compatible', chat_api_base_url='http://localhost/v1',
                      chat_api_model='text', chat_timeout_s=.2)
    app = create_app(config)
    started = asyncio.Event()

    async def slow_answer(provider, messages):
        started.set()
        await asyncio.Event().wait()

    monkeypatch.setattr(TextChat, 'answer', slow_answer)
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url='http://test') as client:
        headers = await session(client)

        async def turn(text):
            return (await client.post('/api/assistant/turn', headers=headers, json={'text': text})).json()

        pending = asyncio.create_task(turn('聊聊月亮'))
        await asyncio.wait_for(started.wait(), 1)
        assert (await client.get('/api/assistant/state', headers=headers)).json()['chat_pending']
        assert (await client.post('/api/distance', json={'status': 'valid', 'distance_m': .2})).json()['level'] == 'critical'
        assert (await client.post('/api/assistant/cancel-chat', headers=headers)).json()['cancelled']
        assert (await pending)['reply'] == ''
        assert '超时' in (await turn('聊聊月亮'))['reply']
        assert '20厘米' in (await turn('声纳距离'))['reply']

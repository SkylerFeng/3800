"""Text-only conversation provider. Routing and navigation stay in the Agent."""
import json

import httpx

from .vision import is_loopback_url


class ChatError(RuntimeError):
    pass


SYSTEM_PROMPT = (
    '你是 3800 的通用聊天助手。用简短、清晰的中文回答，适合语音播报。'
    '你只能回答一般知识和聊天问题。你无法看到现场、读取传感器、获取位置或执行操作。'
    '如果需要实时画面、测距或导航，请用户向 3800 明确提出请求。'
    '不要根据聊天内容给出具体实时转向、避障动作或过马路判断。'
)


class TextChat:
    def __init__(self, config, transport=None):
        self.config = config
        self.transport = transport
        self.url = config.chat_api_base_url or config.vision_api_base_url
        self.model = config.chat_api_model or config.vision_api_model
        self.key = config.chat_api_key or (config.vision_api_key if not config.chat_api_base_url else '')

    @property
    def external(self):
        return bool(self.url) and not is_loopback_url(self.url)

    @property
    def enabled(self):
        return (self.config.chat_provider == 'openai_compatible' and bool(self.url and self.model)
                and (not self.external or self.config.allow_external_chat))

    async def answer(self, messages):
        headers = {'Authorization': 'Bearer ' + self.key} if self.key else {}
        payload = {'model': self.model, 'stream': False, 'messages': [
            {'role': 'system', 'content': SYSTEM_PROMPT}, *messages,
        ]}
        try:
            async with httpx.AsyncClient(transport=self.transport, trust_env=False,
                                         timeout=self.config.chat_timeout_s) as client:
                async with client.stream('POST', self.url.rstrip('/') + '/chat/completions',
                                         headers=headers, json=payload) as response:
                    if response.status_code in (401, 403):
                        raise ChatError('聊天服务认证失败，请检查模型配置。')
                    if response.status_code == 429:
                        raise ChatError('聊天服务繁忙或配额不足，请稍后重试。')
                    if not response.is_success:
                        raise ChatError('聊天服务暂不可用，请稍后重试。')
                    data = bytearray()
                    async for chunk in response.aiter_bytes():
                        if len(data) + len(chunk) > 65536:
                            raise ChatError('聊天回复超过大小限制。')
                        data.extend(chunk)
            answer = json.loads(data)['choices'][0]['message']['content']
            if not isinstance(answer, str) or not answer.strip():
                raise ValueError()
            return answer.strip()[:500]
        except httpx.TimeoutException:
            raise ChatError('聊天模型响应超时，请稍后重试。') from None
        except httpx.RequestError:
            raise ChatError('暂时无法连接聊天服务。') from None
        except (KeyError, IndexError, TypeError, ValueError):
            raise ChatError('聊天模型未返回有效的文字回复。') from None

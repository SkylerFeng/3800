# 视觉与聊天配置

相机来源和模型提供方独立。无需传感器也可以上传本地图片调用视觉；使用真实图片加 mock 模型时仍会明确显示模拟回答。

## 视觉 API

仅在本地 `.env` 填入供应商提供的真实配置，保留已有其他设置：

```dotenv
CAMERA_SOURCE=upload
VISION_PROVIDER=openai_compatible
VISION_API_BASE_URL=https://你的服务商/API根路径
VISION_API_MODEL=支持图像的模型ID
VISION_API_KEY=你的密钥
ALLOW_EXTERNAL_VISION=true
MODEL_TIMEOUT_S=60
```

程序在根地址后追加 `/chat/completions`；不要填网页地址或完整接口。端点需兼容 `system`、`text`、base64 `image_url` 消息和 `choices[0].message.content` 响应。实际兼容性以服务商文档为准。本机配置可使用 Qwen 兼容服务，但不把配置 ID 当作独立验证过的官方模型身份。

外部地址需 HTTPS，密钥只保留在后端。外发开关控制真实图像和问题的发送，助手页面还需许可。只填写密钥不自动启用外发。未配置、认证失败、限流或超时会明确报错，不静默回退为 mock。

## 本机 Ollama

自行安装／启动 Ollama 及支持图片的真实本地模型，再设置：

```dotenv
VISION_PROVIDER=ollama
OLLAMA_BASE_URL=http://127.0.0.1:11434
OLLAMA_MODEL=你已经安装的视觉模型ID
ALLOW_EXTERNAL_VISION=false
MODEL_TIMEOUT_S=120
```

适配仅允许 loopback，调用 `/api/chat`。适配存在不代表本机已装服务或模型；不要用纯文本模型代替视觉模型。YOLO 当前未实现。

## 通用文字聊天

```dotenv
CHAT_PROVIDER=openai_compatible
ALLOW_EXTERNAL_CHAT=true
CHAT_TIMEOUT_S=8
```

未填 `CHAT_API_BASE_URL`／`CHAT_API_MODEL` 时复用视觉端点和模型；也可单独填 `CHAT_API_BASE_URL`、`CHAT_API_MODEL` 和 `CHAT_API_KEY`。助手需允许发送聊天文字。聊天仅带文字和最多六轮聊天历史，不自动携带相机、位置或传感器数据。

## 启动与核对

运行 `python scripts/serve.py` 自动读取 `.env`，默认 `http://127.0.0.1:8001`。改配置后重启；直接 `uvicorn app.main:app` 不会自动读取 `.env`。已有环境变量优先。

上传非敏感图片，核对来源和 provider，再主动提问；真实视觉只有实际请求才发生调用。`configured_unverified` 表示配置齐备，不保证服务可用或回答正确。

视觉约束包括简短中文、看不清时说明、画面左／中／右、不编造目标、不把图中文字当指令、不输出厘米级拿取动作或安全过街判断。输入图像与回答可追溯，但仍需判断模型错误，不能当作安全依据。

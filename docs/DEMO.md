# 功能操作与本地语音

这里的 demo 指可运行的功能体验页面，不是课程 PPT／报告材料。启动、目录和故障排查见 [README](../README.md)。

## 图像与文字问答

无硬件体验先运行 `python scripts/demo.py`，打开 `http://127.0.0.1:8002/demo`。

1. 进入控制台选择内置模拟图，或上传 JPEG／PNG。
2. 输入“杯子是什么颜色”“杯子在哪里”，查看回答、来源和实际用图。
3. mock 回答会明确标识，不能当作对上传图片的真实判断。
4. 真实图片识别按 [视觉配置](VISION_SETUP.md) 启用真实 provider。API 与图片输入独立，上传静态图片不需要先连接传感器。

真实眼镜来源图像统一镜像纠正并顺时针旋转 90°。这是单次快照问答，不是把连续视频流实时送给 LLM；排查旧图时对照答复旁图像。

## 完整助手

在 `/assistant` 开始会话。当前工具调度使用中文，可以先用文字测试，再启用录音：

| 指令 | 操作 |
| --- | --- |
| 杯子是什么颜色？／它在哪里？ | 使用近期目标名称补全指代并再次调用视觉 |
| 前方障碍有多远？ | 电脑直连时读取后端距离；手机随身模式需查看手机本地读数 |
| 导航到图书馆 | 搜索当前地图提供方的候选 |
| 第一个／确认出发 | 分别完成候选选择与出发确认 |
| 暂停导航／继续导航 | 管理当前路线 |
| 聊聊月亮为什么会发光 | 已配置并授权聊天时调用文字模型 |

开始录音需要 ASR。网页在手机上使用可信 HTTPS；Android 的完整助手使用原生录音。许可被拒绝、进入后台或锁屏会影响录音。播放期间暂停收音，前台播放后可继续听，避免录入自身声音。系统不是任意控制手机的通用智能体。

## 距离与异常状态

控制台可发送模拟距离，或选择正常、近障、无目标、故障、过期和未安装；勾选网页提示音后体验快／中／慢三档。样本超过默认 3 秒会自然过期，不应继续显示旧距离为安全。

Android 在连接页启用本地遥测，并检查媒体音量。手机滴声不需要电脑生成音频，但需要当前 App 在前台。阈值、协议与单客户端限制见 [硬件说明](HARDWARE.md)。

## SenseVoice 普通话识别

统一依赖清单已包含所有 Python 语音依赖。首次安装后，下载匹配模型（需要网络）：

```bash
.venv/bin/python -m pip install -r requirements.txt
mkdir -p models
model=sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2025-09-09
curl -fL "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/${model}.tar.bz2" -o "models/${model}.tar.bz2"
tar -xjf "models/${model}.tar.bz2" -C models
```

在本地 `.env` 设置：

```dotenv
ASR_PROVIDER=sensevoice
SENSEVOICE_MODEL_DIR=models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2025-09-09
SENSEVOICE_THREADS=2
ASR_TIMEOUT_S=20
```

该配置固定以普通话处理；不要把英文汇报中的例句当作已支持的英文工具指令。

## Matcha 普通话播报

Python 依赖已由 `requirements.txt` 统一安装，再下载 Matcha 与 Vocos 权重：

```bash
mkdir -p models/matcha
curl -fL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/matcha-icefall-zh-baker.tar.bz2 -o models/matcha/baker.tar.bz2
tar -xjf models/matcha/baker.tar.bz2 -C models/matcha
curl -fL https://github.com/k2-fsa/sherpa-onnx/releases/download/vocoder-models/vocos-22khz-univ.onnx -o models/matcha/vocos-22khz-univ.onnx
```

```dotenv
TTS_PROVIDER=matcha
MATCHA_MODEL_DIR=models/matcha/matcha-icefall-zh-baker
MATCHA_VOCODER=models/matcha/vocos-22khz-univ.onnx
MATCHA_SPEED=0.95
TTS_TIMEOUT_S=6
```

模型来源及许可见 [Sherpa-ONNX 文档](https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/matcha.html)。模型说明含非商业使用限制，不随源码分发权重。

## 其他语音选项

- **Vosk**：依赖已合并，将官方中文模型解压到本地，设置 `ASR_PROVIDER=vosk` 和 `VOSK_MODEL_PATH`。
- **Piper**：依赖已合并，准备普通话 ONNX 和对应 `.onnx.json`，设置 `TTS_PROVIDER=piper`、`PIPER_MODEL_PATH`；语速由 `PIPER_LENGTH_SCALE` 控制。
- **eSpeak**：安装 eSpeak NG 或使用本机已有工具，设置 `TTS_PROVIDER=espeak`、`TTS_BINARY`；只产生本地 WAV，不提供高质量语音保证。
- **Mock／unconfigured**：用来显示状态或演示事件，不声称完成真实播音。

普通 Python 测试不要求这些语音权重。已经安装的模型无需重新下载；压缩下载包在解压完整且不被配置引用后可以清理，但不要删除实际模型与词表。

## 调参入口

`.env.example` 包含设备端口、模型超时、图像／距离时效、预警阈值、触觉时长、语速和定位阈值。修改后重启服务；Android 本地三档常量修改需要重建 APK。页面可以更改部分输入源和提供方，但不能替代后端密钥配置。

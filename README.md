# 3800 · 视障辅助智能交互眼镜

3800 将眼镜画面、语音问答、近距离提醒和地图导航接入一个普通话助手。眼镜负责采集，手机负责随身交互和本地滴声，电脑运行语音识别、Agent 与语音合成；视觉／聊天和高德服务按配置调用。

**无需硬件和密钥即可运行模拟流程。**真实识别、真实地图和实体马达均有独立配置，模拟结果会明确标识。

## 功能与当前边界

| 功能 | 当前实现 |
| --- | --- |
| 场景、颜色和画面方位问答 | 内置图、上传图、ESP32 或手机快照；兼容视觉 API／本地 Ollama；显示实际问答用图 |
| 连续语音与聊天 | 手机原生录音；电脑本地 SenseVoice ASR、Matcha TTS；文字和语音复用助手入口 |
| Agent 与上下文 | 中文规则调度视觉、导航、设备和聊天；记住近期目标，支持“它在哪里”等追问 |
| 声纳与 IMU | 电脑可直连设备；Android 可直接接收 TCP 遥测、显示姿态并播放三档滴声 |
| 地图导航 | 手机定位、高德候选及地址确认、步行路线、项目内播报或交接高德 App |
| 独立模拟运行 | 模拟图像、问答、测距与路线，无外部 AI／地图请求 |

当前手机遥测**不转发电脑**。手机离开 App 前台、锁屏或打开独立高德时，3800 本地遥测／滴声会暂停；高德结束后需手动返回。IMU 不替代 GPS，单点声纳不提供指定物体的精确距离。实体马达响应和外场可靠性仍需验收，系统不是经过安全认证的出行辅助产品。

## 1. 安装

已验证环境为 Ubuntu 22.04、Python 3.10 和 Chrome。建议 Python 3.10+，Windows 使用方式见下文，尚未完整实测。

```bash
cd ~/Coding/3800
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Ubuntu 缺少 venv 支持时安装系统的 `python3-venv`，再重试创建环境。已有 `.venv` 无需重建。

`requirements.txt` 是唯一的 Python 依赖入口，已合并后端、SenseVoice／Matcha、Vosk、Piper 和测试依赖，并锁定当前验证版本。安装依赖不会自动启用语音或外部服务；语音权重、eSpeak NG、Chrome 和 Android 工具链仍需按用途单独准备。模型下载与配置见 [语音说明](docs/DEMO.md)。

## 2. 首次体验：离线模拟

```bash
.venv/bin/python scripts/demo.py
```

打开 <http://127.0.0.1:8002/demo>。该启动器强制使用模拟图像、视觉、遥测和地图，关闭云聊天；本机有 Piper／eSpeak 时可使用本地播报，否则显示模拟播报状态。它不会覆盖已有 `.env`。

可依次操作：

1. 进入控制台，上传图片或选择内置图，输入中文问题，查看明确标注的模拟回答与本次用图。
2. 调整模拟距离或选择故障、无回波、过期状态，检查规则和提示音。
3. 进入导航页，选择模拟路线、内置起点，搜索候选、确认路线并用模拟位置推进。
4. 进入完整助手，用文字切换看图、测距和导航。离线启动器不启用录音识别和云聊天。

模拟回答是脚本结果，不代表图像识别；模拟路线不可用于真实出行。

## 3. 使用已有配置启动

```bash
# 仅首次创建；已有 .env 时保留原文件
[ -f .env ] || cp .env.example .env
.venv/bin/python scripts/serve.py
```

默认监听 `127.0.0.1:8001`。此启动器读取 `.env`，已有进程环境变量优先；修改配置后需重启。**本机已有真实设备和服务配置时，这个入口使用已有配置，不是隔离的模拟环境。**

| 地址 | 用途 |
| --- | --- |
| `/assistant` | 完整文字／语音助手 |
| `/` | 图像、问答、遥测和模块状态控制台 |
| `/navigation` | 定位、地点候选和路线 |
| `/demo` | 功能入口和预设操作 |
| `/docs` | API 文档 |
| `/api/health` | 健康检查 |

端口占用可指定 `--port 8003`，浏览器地址随之调整。保持单个服务进程，不使用多个 worker：图片、任务、会话和路线保存在进程内存中。

Windows PowerShell 使用：

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts\demo.py
# 使用 .env 配置则运行 scripts\serve.py
```

## 4. 手机与眼镜

### 电脑提供 HTTPS

手机麦克风、定位和 Android 接入需要可信 HTTPS。保留已有 CA／证书；服务证书的 IP／主机名必须匹配实际访问地址，手机需信任对应 CA。

在本地 `.env` 设置至少 16 位 ASCII 的 `WEB_ACCESS_PASSWORD`，然后运行：

```bash
.venv/bin/python scripts/serve.py --host 0.0.0.0 --port 8443 \
  --cert certs/campus.crt --key certs/campus.key --require-access
```

手机访问 `https://电脑可达IP:8443/assistant`，用户名 `3800`，密码为本地配置的访问口令。手机不能使用电脑的 `127.0.0.1`；证书失败、网络隔离和端口不通是不同问题。详细定位及高德设置见 [导航说明](docs/NAVIGATION_SETUP.md)。

### Android App

现有安装包在 `artifacts/android/3800-mobile.apk`，可复制到手机，或通过已认证 HTTPS 的 `/api/mobile/apk` 下载。Android 最低版本为 9（API 28）。

1. 手机打开 2.4 GHz 热点，让眼镜连接；在 App 填眼镜当前局域网 IP。
2. 填电脑 HTTPS 地址及访问口令，分别测试取图和电脑连接。
3. 如需本地传感器状态和滴声，启用“手机接收声纳和 IMU”，端口通常为 `9000`。
4. 打开完整助手，按需要授予麦克风、定位以及外发许可，开启连续语音。

电脑可以留在固定位置；手机必须同时能访问眼镜局域网与电脑后端。校园网是否允许互访、热点与上行网络能否并用，取决于实际机型和网络。眼镜 TCP 只接受一个客户端，避免手机和电脑同时占用。

## 5. 配置入口

完整配置与校验见 [.env.example](.env.example) 和 `app/config.py`。各模块独立配置，不使用全局 mock 开关。

| 模块 | 关键设置 | 进一步说明 |
| --- | --- | --- |
| 图像／设备 | `CAMERA_SOURCE`、`TELEMETRY_SOURCE`、`ESP32_HOST`、视频／TCP 端口 | [硬件接入](docs/HARDWARE.md) |
| 视觉 | `VISION_PROVIDER`、API 根地址／模型／密钥、`ALLOW_EXTERNAL_VISION` | [视觉与聊天](docs/VISION_SETUP.md) |
| 聊天 | `CHAT_PROVIDER`、可选独立 API 配置、`ALLOW_EXTERNAL_CHAT` | [视觉与聊天](docs/VISION_SETUP.md) |
| 语音 | `ASR_PROVIDER`、`TTS_PROVIDER`、模型目录、`MATCHA_SPEED` | [操作与语音配置](docs/DEMO.md) |
| 地图 | `MAP_PROVIDER`、`AMAP_API_KEY`、`ALLOW_EXTERNAL_MAPS` | [导航说明](docs/NAVIGATION_SETUP.md) |
| 时效与预警 | 图像／距离／IMU TTL、`CRITICAL_M`／`WARNING_M`／`NOTICE_M` | [硬件接入](docs/HARDWARE.md) |

真实设备画面默认按眼镜安装方向做左右镜像纠正和顺时针 90° 旋转。画面／测距可独立切换。云服务未配置或失败时显示错误，不用模拟结果冒充真实结果。

## 6. 开发与测试

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider
.venv/bin/python -m pip check
```

测试使用生成数据和受控提供方，不需要真机或密钥。当前套件含 141 项 Python 测试；这不是识别正确率或用户实验结果。

Android 构建需要 JDK 11+、Android Platform 34、Build Tools 34.0.0 和 `zip`：

```bash
# 本机兼容入口已指向仓库外的 SDK，可直接执行
bash android/build.sh
# 其他机器也可显式指定 SDK
ANDROID_SDK_ROOT=/你的AndroidSDK目录 bash android/build.sh
```

输出 APK 与开发签名密钥在忽略的 `artifacts/android/`。**保留原签名密钥**，不要把它当缓存删除。Java 遥测测试可独立执行：

```bash
classes=$(mktemp -d)
javac -encoding UTF-8 --release 8 -d "$classes" \
  android/src/edu/aiia/glasses/TelemetryWire.java android/tests/TelemetryWireTest.java
java -ea -cp "$classes" edu.aiia.glasses.TelemetryWireTest
```

可选浏览器回归需要 Chrome；浏览器测试会改变演示状态，只在独立模拟实例运行。`tests/browser_smoke.py`、`tests/browser_navigation.py` 通过 `BROWSER_BASE_URL` 指定测试地址，`CHROME_PATH` 指定浏览器。普通运行与单元测试不需要安装浏览器。

## 7. 项目结构

```text
app/                   Python 后端、设备／AI／地图模块与轻量网页
android/               原生 App、资源、构建脚本与 Java 测试
scripts/               配置启动、离线启动及可选本机代理
tests/                 Python 单元／API 与可选浏览器测试
docs/                  当前使用文档、架构、硬件与 AI Prompt 记录
  updates/             后续更新的独立工作记录
requirements.txt       统一的 Python 依赖（后端、语音及测试）
.env.example           无密钥的配置模板
```

本机另有 Git 忽略的 `.env`、`.venv/`、`models/`、`certs/` 和 `artifacts/`。其中 `artifacts/android/` 是 APK／签名，`artifacts/voice-tools/` 是可选本地语音工具，`artifacts/android-sdk` 是到仓库外 SDK 的兼容链接。它们不是源码，也不是都可以删除的临时文件。

- [代码架构与数据流](docs/ARCHITECTURE.md)
- [四组英文 AI 开发 Prompt 记录](docs/AI_DEVELOPMENT_PROMPTS.md)

## 8. 常见问题

| 现象 | 检查方法 |
| --- | --- |
| 地址打不开／端口占用 | 确认服务进程、实际端口与访问 IP；不要重复启动相同端口 |
| 手机无法访问电脑 | 检查同网可达性、校园网隔离、防火墙及证书 SAN；不要填写电脑 localhost |
| 一直等待传感器数据 | 确认眼镜 IP、TCP 9000、遥测开关以及另一个客户端是否占用；相机正常不代表 TCP 正常 |
| 无滴声 | 开启本地遥测或网页提示音，调媒体音量，保持 App 前台，确认有效距离在 80 cm 内 |
| 模型超时／认证失败 | 检查 API 根地址、模型 ID、密钥、授权和超时；`configured_unverified` 不等于服务可用 |
| 录音失败／无声音 | 检查权限、前台状态、本地语音依赖与模型；网页自动播放可能需要点击播放器 |
| 地点导错 | 听取候选门店名和地址，限制城市并确认实际入口；不要仅凭连锁店关键词直接出发 |
| 问答似乎用了旧画面 | 对照答复旁实际用图及预览；当前是单帧请求，不是实时视频模型 |

图像、录音、位置和任务默认不持久保存；真实视觉、聊天和地图在明确启用后会向所选服务发送相关数据。不要把密钥、访问口令、证书私钥或真实媒体加入源码仓库。提示词和软件规则不保证现场安全。

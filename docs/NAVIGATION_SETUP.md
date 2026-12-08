# 手机定位与高德导航

地图提供真实候选和路线，Agent 管理对话；LLM 不生成没有地图依据的具体转向。定位、地图、视觉和遥测独立配置。

## 模拟路线

运行 `python scripts/demo.py`，打开 `http://127.0.0.1:8002/navigation`。选模拟路线和内置起点，搜索图书馆、确认候选，然后用界面中的位置按钮推进。模拟位置与地点明确标注为虚构，不可用于实际出行。

## 配置高德

在本地 `.env` 使用高德 **Web 服务类型 Key**：

```dotenv
MAP_PROVIDER=amap
AMAP_API_KEY=你的高德Web服务Key
ALLOW_EXTERNAL_MAPS=true
MAP_TIMEOUT_S=10
LOCATION_TTL_S=15
LOCATION_MAX_ACCURACY_M=30
OFF_ROUTE_M=35
ROUTE_MAX_AGE_S=1800
```

启用后会按操作发送搜索词／区域、路线端点和必要的坐标转换请求。Key 仅在后端使用；没有启用外发或配置缺失时会报错，不用虚构路线冒充高德结果。

重启 `scripts/serve.py` 后在助手或导航页启用高德，填写城市能减少连锁店／模糊地名误选。每页最多 20 个搜索候选，可以继续翻页。出发前核对实际门店名与地址；更换目的地或搜索失败时不要沿用旧目标。

## 获取手机位置

网页使用浏览器定位，需要手机信任的 HTTPS、安全上下文和明确权限。服务启动示例：

```bash
.venv/bin/python scripts/serve.py --host 0.0.0.0 --port 8443 \
  --cert certs/campus.crt --key certs/campus.key --require-access
```

先设置 `WEB_ACCESS_PASSWORD`（至少 16 位 ASCII），手机以用户名 `3800` 登录。证书必须对应实际访问 IP／主机名，签发 CA 需被手机信任。手机地址使用 `https://电脑可达IP:8443/navigation` 或 `/assistant`；不能填电脑的 `127.0.0.1`。校园网可能隔离客户端，需要分别验证网络、端口与证书。

App 中也需授予定位权限。普通手机／浏览器输入为 WGS84，后端按需转换到 GCJ02，已是 GCJ02 的数据不重复转换。位置包含精度、时效及来源，过期或不够精确会暂停具体转向。手动起点只用于路线预览。

## 两种导航方式

1. **3800 内部提示**：定位 → 搜索 → 选择候选 → 规划 → 确认出发。项目维护路线步骤，配置 TTS 后播报；位置、路线过期或明显偏离时降级。
2. **高德 App 交接**：说“用高德导航去图书馆”，选择实际地点并“确认出发”；Android 尝试打开高德步行导航。浏览器受跳转规则限制时使用手动链接。高德负责自己的道路底图、路线更新和导航音频。

当前项目内的路线图是几何示意，不是高德完整底图。独立高德结束后需要用户手动切回 3800；没有导航完成自动返回回调。切回前台可衔接原助手会话，但不表示后台仍在收音。

## 使用边界

- 手机的 IMU 不代替 GPS；默认定位有效期 15 秒、最大允许误差 30 m 是规则设置，不是实测定位精度。
- 只有有效新位置能推进路线；重复／乱序样本不能刷新时效或反复确认到达。
- 当前 Android 本地遥测在打开高德／进入后台时暂停，不能假定导航和 3800 滴声始终同时运行。
- 电脑直连模式的障碍优先规则不代表手机遥测已转发电脑；两条链路要分别核对。
- 不判断能否安全过马路，不承诺所有路线无障碍，也不声称可检测所有坑洞、台阶。

官方接口：[地点搜索](https://lbs.amap.com/api/webservice/guide/api-advanced/newpoisearch)、[路线](https://lbs.amap.com/api/webservice/guide/api/newroute)、[坐标转换](https://lbs.amap.com/api/webservice/guide/api/convert)、[Android 步行导航 URI](https://lbs.amap.com/api/amap-mobile/guide/android/walk-navi)。

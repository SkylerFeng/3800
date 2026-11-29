# 工作空间清理与中文旧版 PPT 移除

## 本轮目标

按用户要求删除无用文件和最初的中文 PPT，在不影响现有功能的前提下整理工作空间。保护原有未提交修改与现有英文演示稿。

## 实际改动

- 删除最早中文 PPT/PDF、对应讲稿、清单和渲染预览：`artifacts/presentation/output/`、`render/`、`build_deck.py`。
- 删除后续中文课程模板版 PPT/PDF、讲稿、页面规划、清单与预览；保留英文版 `artifacts/presentation/course-template/english/`。
- 删除未完成的 `artifacts/presentation_v2/`、模板临时预览、未使用的演示专用空虚拟环境、旧中文幻灯片文本抽取文件。
- 删除项目 Python 字节码和 pytest 缓存、可重新编译的 Android 测试 class/JAR/中间 APK，以及零字节的 `artifacts/piper-check.wav`。
- 英文生成器原先从中文版脚本截取辅助函数；现提取为英文目录的 `presentation_helpers.py`，解除依赖后再删除旧脚本。生成器输出采用当前现存英文 PPT 文件名。
- 共删除 392 个文件，逻辑大小 15,175,423 字节，实际分配空间约 15.3 MiB。大型 Android SDK、模拟器与语音模型有开发或回归用途，予以保留，未为追求空间数字移除依赖。

## 保留内容与当前入口

- 应用源码、Android 源码、测试源码、脚本、配置模板、真实 `.env`、证书及 CA、语音模型、主虚拟环境全部保留。
- `artifacts/android/3800-mobile.apk` 与签名密钥保留；APK 仍由现有 API 提供。
- 当前英文演示稿：[PPTX](../../artifacts/presentation/course-template/english/AIAA3800_Assistive_Smart_Glasses.pptx)、[PDF](../../artifacts/presentation/course-template/english/AIAA3800_Assistive_Smart_Glasses_EN.pdf)、[讲稿](../../artifacts/presentation/course-template/english/SPEAKER_NOTES.md)。
- 实际使用的原始课程模板位于 Downloads，未修改。硬件参考源码和固定提交证据保留。
- 历史工作记录不删除，其中旧演示稿链接属于当时的交付记录，文件已被本轮清理；以本记录的英文入口为准。
- 正被 LibreOffice 使用的中文文稿锁文件没有删除或干预进程。已删除对应磁盘文稿，但若当前窗口仍开着旧中文 PPT，重新保存可能再次产生文件。
- 未清理有历史验证用途的截图/日志/音频、Android 模拟器用户数据、SDK 和测试夹具；未更改 Git 历史或提交、推送。

## 验证结果

- 清理前后对 134 个源码、配置、模型、证书、APK、密钥及英文 PPT/PDF 计算 SHA-256：完全一致。英文生成器是有意修改的独立材料工具。
- Python 测试：`PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider`，141 项全部通过。
- Java 遥测测试重新编译到临时目录并运行，拆包、CRC、IMU、三档阈值和过期处理通过。
- `.venv/bin/python -m pip check`：无损坏依赖。
- 英文 PPT 在临时目录成功重新生成，16 页、正文 460 秒；未覆盖现有英文文稿。
- 独立临时离线服务实际启动，健康检查及 `/`、`/assistant`、`/demo`、`/navigation` 均 HTTP 200，验证后已停止该临时进程。
- 不将上述软件检查表述为本轮硬件现场验证。

## 待验收事项

- 打开当前英文 PPT/PDF，确认现存内容符合预期。
- 本轮保留主运行方式，仍按 README 和已有配置启动应用；未修改运行端口、密钥或设备连接配置。

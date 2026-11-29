# 课程模板版 Presentation 重制

## 本轮目标

根据用户提供的 `AIAA3800_Presentation_Requirements.md` 重制课程汇报 PPT。先确定白底学术风格，再规划逐页区域功能，实际使用课程模板，整合硬件与软件，并为已有 Demo 留出展示区域。最新要求为 8 分钟汇报、2 分钟 Q&A，所有成员参与且首次发言介绍姓名。

## 实际改动

- 模板来源：`/home/ache/Downloads/HAI_Course_Project_Presentation_Template/pptx/HAI_Course_Project_Presentation_Template.pptx`。直接载入模板并保留其实际校徽、酒红页眉、浅红页脚和封面装饰，不仅模仿配色。
- 风格：白底、16:9、Noto Sans CJK SC 字体、酒红重点与少量蓝色通信箭头，图表及正文可编辑。
- 先建立 `artifacts/presentation/course-template/页面规划.md`，规定每页上部、内容区、侧栏、底部的用途。
- 制作 13 页正文与 3 页答疑备份，包含 Motivation、Related Work、Methodology、Experimental Procedure、Key Findings。
- 正文计划 460 秒，留 20 秒转场；第 7、9、11 页提供命名的 16:9 Demo 占位区域，分别对应视觉问答、声纳/IMU、地图导航。
- 每页附演讲备注，另导出逐页讲稿提示与计时。成员姓名与实际人数未知，分工仅为三人/四人建议。
- 保留严谨边界：规则路由与会话状态不表述为无限制自主 Agent；手机本地遥测不冒称已上送电脑；历史真机记录不等于当前在线；141 项自动测试不解释为识别准确率；高德独立 App 结束后仍需用户返回。
- 生成可复现脚本、PPTX、PDF、页面预览、计时清单和结构校验结果。旧版演示文稿保留。

## 产物

均位于 `artifacts/presentation/course-template/`：

- `AIAA3800_课程模板_8分钟汇报.pptx`
- `AIAA3800_课程模板_8分钟汇报.pdf`
- `页面规划.md`
- `逐页讲稿与计时.md`
- `build.py`、`manifest.json`、`validation.json`
- `render/`：逐页 PNG 和联系表预览

`artifacts/` 仍按原仓库配置被 Git 忽略；本轮未提交或推送 Git，也未修改运行中的应用、固件或已有业务代码修改。

## 验证结果

- 使用 python-pptx 1.0.2 生成，LibreOffice 7.3 实际打开并转换 PDF，16 页渲染供人工检查。
- 检查 PPTX ZIP 完整性、16 页数量、13 页计时正文、460 秒时长、16 页备注、必需课程章节、3 个 16:9 视频区域、页面元素边界与所有页实际校徽图片：通过。
- PDF 为 16 页；逐页联系表检查主要图表、标题、排版和留白。修正结论页的文字折行，并明确区分 Agent 图像/地图流程与手机本地距离/姿态反馈。
- PPT 制作不更改应用行为，本轮不重复执行无关业务测试。PPT 中引用的 141 项 Python 测试及 Java 协议测试来自同日此前已完成的运行记录，不声称新增用户实验或性能测量。

## 待用户验收

- 补入真实组员姓名，按实际人数分配发言并彩排。
- 用户尚未提供具体视频文件，当前三处为可编辑占位，不能视为已嵌入视频；建议每段约 25 秒，另留 10 秒解说。
- 暂沿用中文汇报；如课程要求英文需再转换语言。
- 正式演示电脑应安装 Noto Sans CJK SC；跨机字体替换可能影响布局，可用随附 PDF 核对。
- 实测识别准确率、延迟分布、导航成功率和视障用户评价尚未开展，不填造数值。

# English course presentation

## 本轮目标

根据用户“用英文”的要求，将最新课程模板版 PPT、演讲备注与页面区域规划制作成英文版，保留中文原件及现有应用修改。

## 实际改动

- 新建 `artifacts/presentation/course-template/english/PAGE_PLAN.md`，先定义英文页面各区域的用途，再生成幻灯片。
- 沿用实际课程模板、白底与酒红色设计、13 页正文加 3 页备份、460 秒内容加 20 秒缓冲及 2 分钟 Q&A。
- 英文内容重新控制字数并调整版面；原始校徽的双语图像保留。
- 为 3 段 Demo 保留 16:9 插入区，姓名和视频继续明确标识为待补。
- 不修改业务代码、硬件固件，不提交或推送 Git。

## 验证结果

- 英文 PPTX 生成成功，LibreOffice 实际打开并导出 16 页 PDF；全部页面已渲染并检查联系表，未发现明显文字溢出或遮挡。
- 结构检查通过：16 页、13 页正文、460 秒内容、20 秒缓冲、3 个 16:9 Demo 区、所有页面备注、必需课程章节、元素边界与 PPTX ZIP 完整性。
- 幻灯片可编辑文字与备注的中文字符检查通过；课程原始校徽为双语图像，按模板保留。
- 英文版文件位于 `artifacts/presentation/course-template/english/`：`AIAA3800_Assistive_Smart_Glasses_EN.pptx`、同名 PDF、`PAGE_PLAN.md`、`SPEAKER_NOTES.md`、`build.py`、`manifest.json`、`validation.json` 及 `render/`。
- 本轮为演示材料翻译与排版调整，未重新运行硬件或应用测试；英文中保留先前验证证据及其适用范围。

## 待验收

- 填写真实组员姓名并分配发言。
- 插入已录制视频，按 25 秒视频和 10 秒说明彩排。
- 检查课程专用术语与实际录制内容一致。

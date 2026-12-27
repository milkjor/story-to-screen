# 子工作流：下游联动（出图 / 出视频 / 存飞书）

> 触发条件：剧本 + 分镜定稿后，用户要生成关键帧、动态预演、成片，或要转存飞书协作
> 触发阶段：P5 之后

---

## 执行序列

```
确认定稿 → 选下游 → 调用对应工具/skill → 回填分镜表（参考图/链接）→ 交付
```

## 详细步骤

| 用户要什么 | 调用 | 说明 |
|---|---|---|
| 关键帧图片（N2） | `image-prompt-guide` skill → `image_generate` / `image_edit` | 用 `templates/keyframe-prompt-template.md` 的英文单行版；同一部片固定风格模块；有角色图时用 `image_edit` 保持一致；文字后期手动加 |
| 动态预演 / AI 视频片段 | `video_generate_submit` + `video_generate_status`（deferred 工具，先 `tool_search`） | 用 `templates/video-prompt-template.md`；每段 ≤15 秒，对应连续 2—4 镜 |
| 用户自己去 Midjourney / 可灵 / Seedance 跑 | 不调用工具 | 交付可复制 prompt + 参数建议（比例、时长、一致性参考图） |
| 配音 / 口播动效成片 | `video-talkcraft` skill | 本 Skill 只负责分镜与声音设计说明 |
| 代码渲染的产品/品牌片 | `promo-video-maker` / `video-shotcraft` skill | 把分镜表作为镜头脚本输入 |
| 存飞书云文档 | 飞书插件 `lark-doc` skill | 剧本 + 分镜方案 Markdown 转飞书文档 |
| 分镜表进多维表格 / 电子表格 | 飞书插件 `lark-base` / `lark-sheets` skill | 字段：镜号、景别、角度、运动、时长、画面、声音、视听理由、Prompt、参考图 |
| 样片拼接（N3） | 给剪映 / CapCut 操作清单 | 导入关键帧 → 按剧本排序 → 加转场（溶解/切换）→ 配 BGM → 快慢交替调节奏 |

## 输入输出规范

| 输入 | 输出 |
|---|---|
| 定稿剧本 + 分镜表 + prompt | 生成的图片/视频链接或文件、回填后的分镜表、飞书文档链接 |

## 中断恢复规则

- 生成消耗额度较大（批量出图/视频）→ 先说明数量，用户确认后执行
- 生成结果风格不一致 → 回到 `self-check-iterate-subflow.md` 追问 6 风格收紧，再重新生成
- 写入飞书前确认目标位置（文件夹 / 知识库 / 新建）

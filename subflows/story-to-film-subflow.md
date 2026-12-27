# 子工作流：故事 → 1 分钟短片方案（模式 A）

> 触发条件：用户只给了故事 / 梗概 / IP 角色，没有剧本
> 触发阶段：P1 → P5 全流程

---

## 执行序列

```
收集输入 → P1 五问 + 结构 → P2 剧本 → P3 分镜 → P4 prompt → P5 校验与自查 → 交付
```

## 详细步骤

1. **收集输入**（最多问 3 个短问题，一次问完）
   - 必需：IP 角色（谁）
   - 可默认：核心主题一句话、调性（默认「现实 + 一丝治愈」）、平台（默认 B 站）、时长（默认 60 秒）
   - 用户说「你定」或不回答 → 用默认值，在输出开头列出「假设」
2. **P1 故事立住** — 读 `frameworks/story-foundation.md`
   - 输出 5 核心问题；检查 Q4 代价是否有「死亡气息」，太轻就加重
   - 输出 Harmon 8 步秒级分配表（每步写一个具体事件，不写抽象描述）
   - 写主题句（≤20 字）
3. **P2 剧本** — 读 `frameworks/screenplay-principles.md`，套 `templates/screenplay-template.md`
   - 60 秒：3—5 场，优先「时长锚点」格式；2—3 分钟：标准格式
   - 列出每场的价值转向
   - 明确写出开场 ↔ 结尾视觉呼应
4. **P3 分镜** — 读 `frameworks/storyboard-method.md`，套 `templates/shot-list-template.md`；定具体景别/角度/运动时查 `frameworks/av-language-core.md` 相关小节
   - 用五步转化法拆，12—15 镜
   - 每镜写「视听理由」
5. **P4 prompt** — 关键 3—5 镜（至少含首镜、尾镜、中点镜）用 `templates/keyframe-prompt-template.md`；用户要动态预演再加 `templates/video-prompt-template.md`
6. **P5 校验** — 把剧本、分镜表写成文件，执行：
   ```bash
   python <skill_dir>/scripts/av_check.py shotlist <分镜表.md> --target 60
   python <skill_dir>/scripts/av_check.py script <剧本.md>
   ```
   有 FAIL/WARN → 进入 `subflows/self-check-iterate-subflow.md` 修复后重跑
7. **交付**

## 输入输出规范

| 输入 | 输出 |
|---|---|
| 角色 + （主题 / 调性 / 平台 / 时长） | ① 假设说明 ② 5 核心问题 ③ Harmon 8 步表 ④ 剧本 ⑤ 分镜表 ⑥ 首尾呼应说明 ⑦ 关键帧 prompt ⑧ 校验结果摘要 |

- 内容较长时写成 Markdown 文件（如 `《片名》-短片方案.md`），聊天里只给摘要 + 文件链接
- 用户习惯飞书协作时，询问是否转存飞书云文档（走 `downstream-combo-subflow.md`）

## 中断恢复规则

- 用户中途改主题或调性 → 从 P1 重来，保留可复用的角色设定
- 用户只改某几镜 → 只改分镜表对应行，重跑 `av_check.py shotlist`，剧本同步修改涉及的场
- 用户说「先只要剧本」→ 停在 P2，交付剧本并说明可继续拆分镜

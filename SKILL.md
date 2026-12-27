---
name: story-to-screen
version: 1.0.0
description: >
  视听语言导演助手：把故事 / IP 角色 / 剧本变成「可拍可生成」的 1 分钟短片方案——
  标准剧本、分镜表（镜号/景别/角度/运动/时长/画面/声音）、关键帧与视频 AI prompt，
  并按课程 110 分评分表评审剧本作业。知识源自 WaytoAGI《视听语言—让故事被看见》课程文档与 52 页课件。
  Use when 用户要写短片剧本、把故事转成分镜、设计镜头（景别/角度/运镜/构图/轴线/用光/色彩/声音/剪辑/蒙太奇）、
  写 Midjourney / 可灵 / Seedance / Runway 分镜 prompt、生成豆包剧本提示词、或评审/打磨剧本作业。
  触发词：视听语言、让故事被看见、分镜、分镜表、镜头清单、shot list、景别、运镜、轴线、越轴、三点布光、
  剧本格式、场景标题、show don't tell、1 分钟短片、Harmon 8 步、豆包剧本模板、剧本作业评分、关键帧 prompt。
metadata:
  author: "Distilled from WaytoAGI IP 影视创作训练营《第四课：视听语言—让故事被看见》（讲师 Joey）"
  license: "仅限个人学习使用；原始课程内容版权归 WaytoAGI 及课程讲师所有，未经许可不得传播售卖"
  tags: [audiovisual-language, screenplay, storyboard, shot-list, ai-prompt, short-film, ip-creation]
  source: "https://waytoagi.feishu.cn/wiki/G6Q2wNQ7yie7XzkwRfKcTqtbnjg"
---

# Story to Screen v1.0.0 —— 让故事被看见

> **核心定位：** 把「文字层面的故事」翻译成「镜头、声音、剪辑」的可执行方案。
> **一句话：** 视听语言是用镜头组成戏的语法；本 Skill 帮你把故事变成剧本 → 分镜 → AI prompt，并逐项自查。
> **架构：** SkillCraft 四层 MECE（frameworks / templates / subflows / examples）+ scripts 确定性校验。

---

## 触发条件

**ACTIVATE WHEN（正向）：**
- 用户给出一个故事 / 梗概 / IP 角色，想要 1—3 分钟短片剧本或分镜
- 用户已有剧本，想转成分镜表、镜头清单或关键帧 prompt
- 用户问某个镜头该怎么拍（景别、角度、运镜、构图、轴线、布光、色彩、声音、剪辑点、蒙太奇）
- 用户要一份可直接丢给豆包 / ChatGPT / Claude 的「1 分钟短片剧本提示词」
- 用户要评审、打分、打磨剧本作业（WaytoAGI 第四课作业 C1—C8 / N1—N3）
- 用户要给 Midjourney / SD / 可灵 / Seedance / Runway / Pika 写分镜 prompt

**DO NOT ACTIVATE WHEN（负向）：**
- 只想写故事内核 / 小说 / 文案，不涉及镜头与剧本格式 → 直接写作
- 要用 Remotion / 代码渲染成片或宣传片 → `promo-video-maker` / `video-shotcraft` / `video-talkcraft`
- 只是要直接出图 / 出视频（prompt 已定）→ 直接调用图像/视频生成工具
- 要做 IP 角色原型设计（Jung 12 / Vogler 7）→ 属于下一课内容，本 Skill 不覆盖

---

## 路由逻辑

```
用户输入
  │
  ├─ 只有故事 / 梗概 / 角色 → 模式 A：故事 → 1 分钟短片方案   → subflows/story-to-film-subflow.md
  ├─ 已有剧本，要分镜       → 模式 B：剧本 → 分镜表           → subflows/script-to-storyboard-subflow.md
  ├─ 已有剧本/作业，要评审   → 模式 C：剧本评审打分             → subflows/script-review-subflow.md
  ├─ 要可复制的 AI 提示词    → 模式 D：输出提示词模板           → templates/ 对应模板（填好变量再给）
  ├─ 问镜头/视听概念         → 模式 E：视听语言咨询             → frameworks/av-language-core.md 对应小节
  └─ 方案已出，要打磨 / 出图出视频 → subflows/self-check-iterate-subflow.md → subflows/downstream-combo-subflow.md
```

缺信息时最多问 3 个短问题：**角色是谁 / 核心主题一句话 / 调性 + 平台 + 时长**。其余用默认值：时长 60 秒、平台 B 站、调性「现实 + 一丝治愈」，并在输出开头注明假设。

---

## 工作流（5 阶段）

| 阶段 | 做什么 | 加载文件 | 交付 |
|---|---|---|---|
| **P1 故事立住** | 回答 5 核心问题（主角 Want/Need、目标、阻碍、代价、为什么是现在）；选 Harmon 8 步（短片推荐）或 McKee 五结构 | `frameworks/story-foundation.md` | 5 问答案 + 结构骨架（秒级分配） |
| **P2 写剧本** | 场景标题 + 动作描写 + 对白；show don't tell；每场戏价值转向；1 分钟用「时长锚点」半剧本半分镜格式 | `frameworks/screenplay-principles.md` + `templates/screenplay-template.md` | 标准格式剧本，末行「主题：……」 |
| **P3 拆分镜** | 五步转化法：拆场 → 拆镜 → 定景别角度 → 定运动 → 定声音时长 | `frameworks/storyboard-method.md` + `frameworks/av-language-core.md` + `templates/shot-list-template.md` | 12—15 镜（1 分钟）/ 12—20 镜（作业）分镜表 |
| **P4 写 prompt** | 关键 3—5 镜写静态参考图 prompt；需要动态预演时写视频 prompt | `templates/keyframe-prompt-template.md` / `templates/video-prompt-template.md` | 可直接粘贴的中英 prompt |
| **P5 自查迭代** | 跑 `scripts/av_check.py`；按 A/B/C 三类清单自查；用 6 条追问修补 | `subflows/self-check-iterate-subflow.md` | 校验报告 + 修订版 |

---

## 铁律

| # | 铁律 | 违反后果 |
|---|---|---|
| 1 | **先立故事再谈镜头**：5 核心问题答不出，不进入分镜 | 镜头漂亮但「无戏」 |
| 2 | **只写摄影机拍得到的**：禁用「他想/她觉得/感到/心里」，内心一律外化为动作 | 剧本变小说，AI 生成画面空洞 |
| 3 | **每场戏必须价值转向**（A → 非 A），没有转向的戏删掉 | 节奏平、没张力 |
| 4 | **分镜总时长必须对齐目标时长**（60 秒 ±2 秒），用脚本算，不靠估 | 时间膨胀、成片超时 |
| 5 | **不连续 3 个同景别；运动镜与固定镜交替；声音写满三要素**（对白/音效/音乐，安静处标「静默」） | 画面单调、声音单薄（AI 初稿三大常见错误） |
| 6 | **开场画面与结尾画面必须视觉呼应**（同场景/同物件/同构图/镜像对照之一，并写明呼应点） | 结尾没有回响，主题落不下来 |
| 7 | **守 180° 轴线**：同场戏人物左右关系不变；越轴必须有过渡桥；AI prompt 写明朝向 | 空间感崩塌 |
| 8 | **AI 初稿绝不直接交付**，至少一轮自查 + 迭代 | 敷衍的代价、平均的节奏直接漏出去 |
| 9 | **评审作业时引用原句给证据**，按评分表给分，不凭印象 | 评分不可复核 |

---

## 文件索引

### frameworks/ 知识库（5 个）— WHY

| # | 文件 | 内容 | 对应阶段 | 版本引入 |
|---|---|---|---|---|
| 1 | `story-foundation.md` | 故事 = 因果链 + 情感曲线、5 核心问题、McKee 五结构、Harmon 8 步、Want vs Need | P1 | v1.0.0 |
| 2 | `av-language-core.md` | 视听语言 1.1—1.12：定义、摄影机意识、景别、角度、运动、构图、轴线、用光、色彩、声音、剪辑、蒙太奇 | P3 / 模式 E | v1.0.0 |
| 3 | `screenplay-principles.md` | 剧本≠小说、show don't tell、价值转向、标准格式规则、1 分钟短片时间结构与五个「一」 | P2 | v1.0.0 |
| 4 | `storyboard-method.md` | 分镜两种形态与四大功能、标准列/可选列、五步转化法、问题清单法、时间膨胀陷阱、AI 分镜 5 步工作流与陷阱 | P3 | v1.0.0 |
| 5 | `references-and-tools.md` | 中外教材、理论原典、分类片单、AI 生图/视频/声音/剪辑工具清单 | 全局 | v1.0.0 |

### templates/ 输出模板（6 个）— WHAT

| # | 文件 | 对应阶段 | 版本引入 |
|---|---|---|---|
| 1 | `screenplay-template.md` | P2 标准剧本 + 时长锚点格式 | v1.0.0 |
| 2 | `shot-list-template.md` | P3 分镜表（核心 7 列 + 可选列） | v1.0.0 |
| 3 | `doubao-short-film-prompt.md` | 模式 D：豆包一键出剧本 + 分镜 + prompt 的完整提示词 | v1.0.0 |
| 4 | `keyframe-prompt-template.md` | P4 静态参考图 9 模块 prompt | v1.0.0 |
| 5 | `video-prompt-template.md` | P4 动态分镜 / 15 秒片段工业级 prompt | v1.0.0 |
| 6 | `review-scorecard-template.md` | 模式 C 评审报告（C1—C8 + N1—N3，满分 110） | v1.0.0 |

### subflows/ 子工作流（5 个）— HOW

| # | 文件 | 触发条件 | 版本引入 |
|---|---|---|---|
| 1 | `story-to-film-subflow.md` | 模式 A：只有故事/角色 | v1.0.0 |
| 2 | `script-to-storyboard-subflow.md` | 模式 B：已有剧本要分镜 | v1.0.0 |
| 3 | `script-review-subflow.md` | 模式 C：评审/打分剧本 | v1.0.0 |
| 4 | `self-check-iterate-subflow.md` | 任一方案产出后（P5） | v1.0.0 |
| 5 | `downstream-combo-subflow.md` | 方案定稿后要出图/出视频/存飞书 | v1.0.0 |

### examples/ 示例（2 个）— SHOW

| # | 文件 | 场景 | 版本引入 |
|---|---|---|---|
| 1 | `two-controllers-example.md` | 《两个人的手柄》：输入 → 5 问 → Harmon 8 步 → 12 镜分镜 → 首尾呼应 → prompt | v1.0.0 |
| 2 | `last-subway-review-example.md` | 《最后一班地铁》优秀剧本 + 按评分表评审的输出样例 | v1.0.0 |

### scripts/ 确定性校验（1 个）

| # | 文件 | 用途 | 版本引入 |
|---|---|---|---|
| 1 | `av_check.py` | `shotlist`：分镜表总时长 / 连续同景别 / 运动交替 / 声音三要素 / 首尾景别；`script`：场景标题、心理描写词、主题行、字数 | v1.0.0 |

用法：

```bash
python scripts/av_check.py shotlist <分镜表.md> --target 60
python scripts/av_check.py script <剧本.md>
```

---

## 架构全景图

```
┌──────────────────────────────────────────────────────────────┐
│ SKILL.md  触发 + 路由(A–E) + 5 阶段工作流 + 9 条铁律 + 索引    │
├──────────────────────────────────────────────────────────────┤
│ frameworks/  WHY  故事基础 · 视听语言 12 块 · 剧本 · 分镜 · 参考 │
│ templates/   WHAT 剧本 · 分镜表 · 豆包提示词 · 图/视频 prompt · 评分卡 │
│ subflows/    HOW  故事→片 · 剧本→分镜 · 评审 · 自查迭代 · 下游联动 │
│ examples/    SHOW 两个人的手柄 · 最后一班地铁                    │
│ scripts/     av_check.py（时长/景别/心理词等可计算项）           │
└──────────────────────────────────────────────────────────────┘
```

---

## 完整演示

**用户输入：**「我有个 IP：一只总被落在快递柜里的橘猫『柜柜』，帮我做个 1 分钟短片方案。」

1. 路由 → 模式 A，加载 `subflows/story-to-film-subflow.md`
2. 缺主题与调性 → 只问 1 次（主题一句话 / 调性 / 平台），用户未答则用默认值并注明
3. 加载 `frameworks/story-foundation.md` → 输出 5 核心问题 + Harmon 8 步秒级分配
4. 加载 `frameworks/screenplay-principles.md` + `templates/screenplay-template.md` → 时长锚点剧本
5. 加载 `frameworks/storyboard-method.md` + `templates/shot-list-template.md`（按需查 `av-language-core.md`）→ 12—15 镜分镜表
6. 加载 `templates/keyframe-prompt-template.md` → 关键 3—5 镜英文 prompt
7. 把分镜表写成文件 → 运行 `scripts/av_check.py shotlist` → 不通过则按 `subflows/self-check-iterate-subflow.md` 修
8. 交付：剧本 + 分镜表 + prompt + 校验结果；询问是否进入 `downstream-combo-subflow.md` 出图

---

## 核心引用

- 「文字是用字组成句子；视听语言是用镜头组成戏。」
- 「远景看世界，中景看动作，近景看情绪，特写看灵魂。」
- 「蒙太奇不是拼接，是化学反应——1 + 1 = 3。」
- 「没有完美的提示词，只有迭代到位的对话。」
- 「剧本不是用来读的，是用来拍的。」

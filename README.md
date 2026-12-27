# Story to Screen —— 让故事被看见

一套中文视听语言导演助手 Agent Skill（v1.0.0），把故事、梗概、IP 角色或已有剧本转化为**可拍、可生成**的 1 分钟短片可执行方案：标准剧本、分镜表（镜号 / 景别 / 角度 / 运动 / 时长 / 画面 / 声音）、关键帧与视频 AI Prompt，并支持按 110 分评分表评审剧本作业与确定性脚本校验。

知识蒸馏自 WaytoAGI IP 影视创作训练营《第四课：视听语言—让故事被看见》。

## 适用场景

- **模式 A（故事 → 1 分钟短片方案）**：只有故事、梗概或 IP 角色，产出 5 核心问题、Harmon 8 步结构、标准剧本、12—15 镜分镜表与关键帧 Prompt
- **模式 B（剧本 → 分镜表）**：已有剧本，按五步转化法拆分为标准分镜表与镜头清单
- **模式 C（剧本评审打分）**：按课程评分表（C1—C8 + N1—N3，满分 110 分）引用原句逐项评审并给出修改建议
- **模式 D（提示词模板）**：直接填充输出豆包剧本模板、Midjourney / SD 关键帧 Prompt、可灵 / Seedance / Runway 动态视频 Prompt
- **模式 E（视听语言咨询）**：景别、角度、运镜、构图、180° 轴线、三点布光、色彩、声音、剪辑与蒙太奇问答

## 安装与使用

### 方式一：使用 `skills` CLI 安装

```bash
npx -y skills add milkjor/story-to-screen -g --all
```

### 方式二：手动放置目录

将本仓库作为名为 `story-to-screen` 的目录放入支持 Agent Skill 的工具目录（如 `.agents/skills/story-to-screen/`），确保目录根下可直接找到 `SKILL.md`。

### 快速开始示例

- 「我有个 IP：一只总被落在快递柜里的橘猫『柜柜』，帮我用 `$story-to-screen` 做个 1 分钟短片方案。」
- 「帮我把这段 1 分钟剧本转成分镜表，并生成关键 4 镜的 Midjourney 英文 prompt。」
- 「按评分表帮我评审这份剧本作业，指出越轴、心理描写和节奏问题。」

## 仓库结构

```text
story-to-screen/
├── SKILL.md                  # 触发条件、A–E 路由、P1–P5 工作流与 9 条铁律
├── CHANGELOG.md              # 版本变更记录
├── frameworks/               # WHY：故事基础、视听语言 12 模块、剧本与分镜方法、参考片单与工具
├── templates/                # WHAT：剧本、分镜表、豆包提示词、关键帧/视频 Prompt、评审评分卡
├── subflows/                 # HOW：故事→片、剧本→分镜、评审、自查迭代、下游联动子流程
├── examples/                 # SHOW：《两个人的手柄》全流程样例、《最后一班地铁》评审样例
└── scripts/
    └── av_check.py           # 确定性校验脚本（Python 标准库）
```

## 本地校验脚本

在仓库根目录运行（仅依赖 Python 3 标准库）：

```bash
# 校验分镜表（总时长、连续同景别、运动镜交替、声音三要素、首尾景别）
python scripts/av_check.py shotlist <分镜表.md> --target 60

# 校验剧本（场景标题、心理描写禁用词、主题行、字数）
python scripts/av_check.py script <剧本.md>
```

## 来源与声明

- 课程来源：[WaytoAGI IP 影视创作训练营《第四课：视听语言—让故事被看见》](https://waytoagi.feishu.cn/wiki/G6Q2wNQ7yie7XzkwRfKcTqtbnjg)
- 版权声明：原始课程内容版权归 WaytoAGI 及课程讲师所有，本 Skill 仅供个人学习交流使用，未经许可不得用于商业售卖。

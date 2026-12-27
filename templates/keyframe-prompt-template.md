# 静态参考图 prompt 模板（九模块）

> 对应阶段：P4 写 prompt（关键帧 / 分镜参考图）
> 用途：Midjourney / Stable Diffusion / 可灵图像版
> 原则：结构越完整，出图越精准；每模块 1—3 句

---

## 输出结构

```text
【整体设定】媒介类型 / 风格定位 / 画面比例 / 核心视觉看点
【角色 · 主体】形象特征 + 穿搭配饰 + 气质 + 姿态 + 视线方向 + 表情
【场景 · 环境】核心要素 + 材质质感 + 时间（日 / 夜 / 黄昏）+ 季节 + 标志性细节
【道具元素】关键道具 + 摆放位置 + 质感（若有）
【特效 · 氛围】能量特效 / 粒子 / 烟雾 / 空间扭曲（若有）+ 明确禁用项
【镜头与构图】景别 + 角度（俯 / 仰 / 平 / 倾斜）+ 焦距 + 构图法则（三分 / 对称 / 留白）
【光影】主光方向与硬度 + 辅光 + 轮廓光 + 色温 + 明暗对比
【色调】主色调 + 辅助色 + 饱和度 + 对比度
【风格关键词（英文补充）】渲染风格 + cinematic composition + lighting 描述 + texture 笔触 + 噪点要求
```

交付时每个关键镜头给两版：
1. **九模块中文结构版**（便于修改）
2. **单行英文版**（直接粘贴进 MJ / 可灵）

## 字段定义（与视听语言对照）

| 模块 | 从分镜表取什么 | 术语提示 |
|---|---|---|
| 镜头与构图 | 景别、角度 | extreme long shot / long / full / medium / medium close-up / close-up / extreme close-up；high angle / low angle / eye level / dutch angle / over-the-shoulder / POV / bird's eye；rule of thirds / symmetry / negative space / leading lines |
| 光影 | 画面描述 + 情绪 | key light 45°, soft fill from left, rim light from behind, hard light, silhouette, 3200K warm / 5600K daylight / cool moonlight |
| 色调 | 统一风格 | teal & orange, low saturation cold blue, soft amber and teal |
| 角色 · 主体 | 角色设定 | 必写视线方向与朝向（防越轴），如 facing right |

## 示例（《两个人的手柄》镜号 12）

```text
A medium-wide shot of two people sitting on a sofa in front of a 65-inch TV, dim cozy living room late evening, screen showing a chaotic Overcooked kitchen scene with fire, warm bokeh from a small floor lamp, anamorphic lens flare, domestic palette of soft amber and teal, 35mm film grain, 4-second hold
```

## 一致性规则

- 同一部片固定【整体设定】【色调】【风格关键词】，只换主体、场景、镜头模块
- 角色用同一段外观描述 + 同一张角色参考图（MJ `--cref` / 可灵主体参考），避免逐镜漂移
- 文字、logo 不要求 AI 生成——后期手动添加

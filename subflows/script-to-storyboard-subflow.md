# 子工作流：剧本 → 分镜表（模式 B）

> 触发条件：用户已有剧本（或时长锚点稿），要分镜表 / 镜头清单 / 关键帧
> 触发阶段：P3 → P5

---

## 执行序列

```
读剧本 → 剧本快检 → 五步转化 → 时长对齐 → 首尾/轴线/风格标注 → prompt（可选）→ 校验 → 交付
```

## 详细步骤

1. **读剧本**：文件用 `read`；飞书文档用 `lark-cli docs +fetch --doc <url> --as user --doc-format markdown`
2. **剧本快检**：运行 `scripts/av_check.py script <剧本.md>`。有大量心理描写词或缺场景标题时，先提示用户「拆分镜前建议先修剧本」，并给出具体位置；用户坚持则继续，在画面描述中把心理词外化为动作
3. **确认目标时长**：剧本标注了就用；没标注按场数估（3—5 场 ≈ 60 秒）并告知
4. **五步转化**（`frameworks/storyboard-method.md`）
   - 拆场：每个场景标题一组
   - 拆镜：每次情感或注意力焦点变化 → 新镜；用「问题清单法」查漏
   - 定景别与角度：查 `frameworks/av-language-core.md` 1.3 / 1.4
   - 定运动：查 1.5；运动镜与固定镜交替
   - 定声音与时长：三要素齐全，安静处写「静默」
5. **时长对齐**：逐镜累加；超出优先压缩中段，不足优先加长 Find / Take 两个情感节点
6. **标注**：首尾呼应、对话场的轴线（谁在左谁在右）、统一视觉风格
7. **prompt（用户要关键帧/动态预演时）**：`templates/keyframe-prompt-template.md` / `templates/video-prompt-template.md`
8. **校验**：分镜表写入文件 → `scripts/av_check.py shotlist <file> --target <秒数>` → 修到无 FAIL

## 输入输出规范

| 输入 | 输出 |
|---|---|
| 剧本（文本 / 文件 / 飞书链接）+ 目标时长 | 分镜表（`templates/shot-list-template.md` 格式）+ 合计时长 + 首尾呼应 + 轴线说明 + （可选）prompt + 校验摘要 |

用户要表格协作时：可导出 CSV，或按飞书偏好写入多维表格 / 电子表格（`downstream-combo-subflow.md`）。

## 中断恢复规则

- 剧本中途修改 → 只重拆受影响的场，镜号顺延并重跑校验
- 用户要求「更电影感」→ 进入 `self-check-iterate-subflow.md` 的风格收紧 + 景别打散追问

#!/usr/bin/env python3
"""av_check.py - deterministic checks for story-to-screen skill.

Usage:
  python av_check.py shotlist <file.md> [--target 60] [--tolerance 2]
  python av_check.py script   <file.md>

shotlist: parses the first Markdown table whose header contains 镜号/景别/时长.
script:   checks scene headings, inner-monologue words, theme line, length.
Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = usage / parse error.
"""
import argparse
import re
import sys

SHOT_SIZES = ["大远景", "中全景", "中近景", "大特写", "远景", "全景", "中景", "近景", "特写", "中近"]
SIZE_ORDER = {"大远景": 0, "远景": 1, "全景": 2, "中全景": 3, "中景": 4,
              "中近景": 5, "中近": 5, "近景": 6, "特写": 7, "大特写": 8}
FIXED_WORDS = ["固定", "静止", "fixed", "定机位"]
SOUND_KEYS = {
    "dialogue": ["对白", "台词", "说", "「", "\u201c", '"', "独白", "旁白", "嗯", "喊"],
    "sfx": ["音效", "声", "响", "SFX", "sfx", "嗡", "咔", "啪", "敲"],
    "music": ["音乐", "配乐", "BGM", "bgm", "旋律", "乐起", "钢琴", "弦乐"],
    "silence": ["静默", "无声", "silence"],
}
INNER_WORDS = ["他想", "她想", "我想", "心想", "觉得", "感到", "感觉到", "心里", "内心",
               "意识到", "回忆起", "想起", "心如", "心乱", "暗自"]
SCENE_RE = re.compile(r"(内景|外景|内/外景|INT\.|EXT\.)")
TIME_WORDS = ["日", "夜", "白天", "夜晚", "黄昏", "傍晚", "清晨", "拂晓", "早晨", "下午",
              "上午", "中午", "深夜", "凌晨", "DAY", "NIGHT", "DUSK", "DAWN"]


def read(path):
    with open(path, "rb") as f:
        raw = f.read()
    for enc in ("utf-8-sig", "utf-16", "gbk"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def parse_table(text):
    lines = [l.strip() for l in text.splitlines()]
    for i, line in enumerate(lines):
        if line.startswith("|") and "镜号" in line and "时长" in line:
            header = [c.strip() for c in line.strip("|").split("|")]
            rows = []
            for l in lines[i + 2:]:
                if not l.startswith("|"):
                    break
                cells = [c.strip() for c in l.strip("|").split("|")]
                if len(cells) < len(header):
                    cells += [""] * (len(header) - len(cells))
                rows.append(dict(zip(header, cells)))
            return header, rows
    return None, []


def col(header, *names):
    for n in names:
        for h in header:
            if n in h:
                return h
    return None


def norm_size(s):
    for k in SHOT_SIZES:
        if k in s:
            return "中近景" if k == "中近" else k
    return s or "?"


def parse_seconds(s):
    m = re.findall(r"(\d+(?:\.\d+)?)", s or "")
    if not m:
        return None
    if re.search(r"\d+\s*[—–-]\s*\d+", s):  # range like 3-4s -> take upper
        return float(m[-1])
    return float(m[0])


def check_shotlist(path, target, tol):
    header, rows = parse_table(read(path))
    if not header:
        print("ERROR: 未找到包含「镜号 / 时长」的分镜表")
        return 2
    rows = [r for r in rows if re.search(r"\d", r.get(col(header, "镜号"), ""))]
    c_size, c_move = col(header, "景别"), col(header, "运动")
    c_dur, c_sound = col(header, "时长"), col(header, "声音")
    fails, warns = [], []

    durs, sizes, moves = [], [], []
    for r in rows:
        d = parse_seconds(r.get(c_dur, ""))
        durs.append(d)
        sizes.append(norm_size(r.get(c_size, "")) if c_size else "?")
        moves.append(r.get(c_move, "") if c_move else "")

    n = len(rows)
    total = sum(d for d in durs if d)
    missing = [i + 1 for i, d in enumerate(durs) if d is None]
    print(f"镜头数: {n}")
    print(f"总时长: {total:g}s（目标 {target:g}s ±{tol:g}）")
    if missing:
        fails.append(f"镜 {missing} 缺少时长")
    if abs(total - target) > tol:
        fails.append(f"总时长 {total:g}s 偏离目标 {target:g}s 超过 {tol:g}s")
    if target <= 75 and not 10 <= n <= 20:
        warns.append(f"1 分钟短片建议 12—15 镜（作业 12—20），当前 {n}")

    # consecutive same shot size
    run = 1
    for i in range(1, n):
        run = run + 1 if sizes[i] == sizes[i - 1] else 1
        if run == 3:
            fails.append(f"镜 {i-1}—{i+1} 连续 3 个「{sizes[i]}」")
    # movement alternation
    is_move = [bool(m) and not any(w in m for w in FIXED_WORDS) for m in moves]
    run = 0
    for i, mv in enumerate(is_move):
        run = run + 1 if mv else 0
        if run == 3:
            warns.append(f"镜 {i-1}—{i+1} 连续 3 个运动镜头，注意交替")
    if n and not any(is_move):
        warns.append("全片没有运动镜头，可能单调")
    if n and all(is_move):
        warns.append("全片都是运动镜头，缺少凝视与停顿")
    # size distribution
    if n:
        top = max(set(sizes), key=sizes.count)
        if n >= 4 and sizes.count(top) / n >= 0.5:
            warns.append(f"「{top}」占 {sizes.count(top)}/{n}，景别过于集中")
        first, last = SIZE_ORDER.get(sizes[0]), SIZE_ORDER.get(sizes[-1])
        if first is not None and last is not None and abs(first - last) < 2 and sizes[0] != sizes[-1]:
            warns.append(f"首镜「{sizes[0]}」与尾镜「{sizes[-1]}」景别接近，检查是否形成对照或刻意镜像")
    # sound
    if c_sound:
        joined = " ".join(r.get(c_sound, "") for r in rows)
        has = {k: any(w in joined for w in v) for k, v in SOUND_KEYS.items()}
        lacking = [name for key, name in (("dialogue", "对白"), ("sfx", "音效"), ("music", "音乐"))
                   if not has[key]]
        if lacking:
            warns.append(f"全片声音描述缺少：{'、'.join(lacking)}（无对白的片可忽略对白项）")
        empty = [i + 1 for i, r in enumerate(rows) if not r.get(c_sound, "").strip()]
        if empty:
            fails.append(f"镜 {empty} 声音描述为空（有意安静请写「静默」）")
    else:
        fails.append("分镜表缺少「声音」列")

    print("景别序列: " + " → ".join(sizes))
    return report(fails, warns)


def check_script(path):
    text = read(path)
    lines = [l.strip().lstrip("#").strip() for l in text.splitlines()]
    fails, warns = [], []
    heads = [l for l in lines if SCENE_RE.search(l) and len(l) <= 40]
    incomplete = [h for h in heads if not any(t in h for t in TIME_WORDS)]
    print(f"场景标题: {len(heads)} 个")
    for h in heads:
        print(f"  - {h}")
    if not heads:
        fails.append("未找到场景标题（内景/外景 + 地点 + 时间）")
    if incomplete:
        warns.append(f"以下场景标题缺少时间：{incomplete}")

    hits = []
    for idx, l in enumerate(lines, 1):
        if not l or l.startswith("主题") or l.startswith("|") or l.startswith(">"):
            continue
        for w in INNER_WORDS:
            if w in l:
                hits.append((idx, w, l[:40]))
    print(f"心理描写词: {len(hits)} 处")
    for idx, w, l in hits[:15]:
        print(f"  - 第 {idx} 行「{w}」: {l}")
    if len(hits) > 5:
        fails.append(f"心理描写词 {len(hits)} 处（>5 需改写为外在动作）")
    elif hits:
        warns.append(f"心理描写词 {len(hits)} 处，逐一确认是否可外化为动作")

    theme = [l for l in lines if re.match(r"^主题\s*[:：]", l)]
    tail = [l for l in lines if l][-3:]
    if not theme:
        fails.append("缺少「主题：【…】」行")
    else:
        t = re.sub(r"^主题\s*[:：]\s*", "", theme[-1]).strip("【】[] ")
        print(f"主题: {t}（{len(t)} 字）")
        if len(t) > 20:
            warns.append("主题超过 20 字")
        if theme[-1] not in tail:
            warns.append("主题行不在剧本最后")

    body = re.sub(r"\s", "", text)
    chars = len(re.findall(r"[\u4e00-\u9fff]", body))
    print(f"中文字数: {chars}")
    if chars < 500:
        warns.append("剧本少于 500 字（1—3 分钟建议 500—3000 字）")
    if chars > 3000:
        warns.append("剧本超过 3000 字，考虑删减或合并场景")
    return report(fails, warns)


def report(fails, warns):
    print()
    for f in fails:
        print(f"FAIL  {f}")
    for w in warns:
        print(f"WARN  {w}")
    if not fails and not warns:
        print("PASS  全部检查通过")
    elif not fails:
        print("PASS  无硬性错误（请处理 WARN）")
    return 1 if fails else 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="story-to-screen 校验工具")
    sub = p.add_subparsers(dest="cmd", required=True)
    s1 = sub.add_parser("shotlist")
    s1.add_argument("file")
    s1.add_argument("--target", type=float, default=60)
    s1.add_argument("--tolerance", type=float, default=2)
    s2 = sub.add_parser("script")
    s2.add_argument("file")
    a = p.parse_args()
    if a.cmd == "shotlist":
        sys.exit(check_shotlist(a.file, a.target, a.tolerance))
    sys.exit(check_script(a.file))


if __name__ == "__main__":
    main()

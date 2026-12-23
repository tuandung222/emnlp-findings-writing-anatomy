#!/usr/bin/env python3
"""Đo cách viết của EDWARD-NMT (arXiv:2610.32115v1) và so introduction với 13 paper đoạt giải.

    python3 scripts/measure.py

Tải bản HTML từ arXiv vào .cache/ (không đưa lên git), ghi số đo vào data/metrics.json
rồi vẽ lại các hình trong snippets/. Chỉ lưu số đo, không lưu nội dung paper.
"""
import html
import json
import re
import statistics as st
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER = "2610.32115v1"
SHORT, LONG = 12, 35
SECTIONS = [("abstract1", "Abstract"), ("S1", "Introduction"), ("S2", "Related work"),
            ("S3", "Phương pháp"), ("S4", "Thiết lập"), ("S5", "Kết quả"),
            ("S6", "Kết luận"), ("Sx1", "Hạn chế"), ("A1", "Phụ lục A"), ("A2", "Phụ lục B")]

# Từ đứng đầu câu và báo trước vai trò của câu.
SIGNPOST = (r"^(First|Second|Third|Finally|Consequently|However|While|Although|Despite|To [a-z]+|In summary|"
            r"Moreover|Furthermore|Thus|Therefore|In contrast|Specifically|Then|Next|Hence|Yet|But|Instead|"
            r"Rather|In particular|For example|Conversely|Similarly)\b")
PURPOSE = r"^To [a-z]"
PRAISE = (r"(?i)\b(novel|seamless\w*|robust\w*|crucial\w*|significant\w*|highly|strong|powerful|superior|"
          r"remarkabl\w*|high-performing|state-of-the-art)\b")


def load(i):
    f = ROOT / ".cache" / f"{i}.html"
    if not f.exists():
        f.parent.mkdir(exist_ok=True)
        req = urllib.request.Request(f"https://arxiv.org/html/{i}", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            f.write_bytes(r.read())
    return f.read_text("utf-8", "ignore")


def to_text(s):
    s = re.sub(r'(?s)<span[^>]*class="ltx_note[ "].*?</span></span></span>', "", s)
    s = re.sub(r"(?s)<cite.*?</cite>", " [C] ", s)
    s = re.sub(r"(?s)<math.*?</math>", " MATH ", s)  # mỗi công thức tính là một từ
    s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s)))
    s = re.sub(r"[(\[]\s*\[C\]\s*[)\]]", "[C]", s)
    # Công thức ghép vào chữ bằng dấu gạch hoặc nằm giữa hai mã ngôn ngữ thì không tính là từ riêng.
    s = re.sub(r"\bMATH -", "MATH-", re.sub(r"(top-) MATH", r"\1MATH", s))
    s = re.sub(r"\b(En|De|Vi|XX) MATH (En|De|Vi|XX)\b", r"\1-\2", s)
    return re.sub(r"\s+([.,;:)])", r"\1", s).strip()


def sentences(t):
    t = re.sub(r"\b(e\.g|i\.e|et al|Fig|Figs|Tab|Sec|Secs|Sect|Sects|Eq|cf|vs|Sym|Asym)\.", r"\1§", t)
    out = []
    for p in re.split(r"(?<=[.?!”’])\s+(?=(?!\[C\])[A-Z“‘(\[])", t):
        if out and re.search(r"[^.?!][”’]$", out[-1]):
            out[-1] += " " + p
        else:
            out.append(p)
    return [p.replace("§", ".") for p in out if p.strip()]


def n_words(s):
    return len(re.sub(r"\s*\[C\]", "", s).split())  # bỏ cả khoảng trắng để dấu câu sau trích dẫn không thành một từ


def section(doc, sid):
    """Các đoạn của một mục, mỗi đoạn là một danh sách câu. Bỏ chú thích hình, bảng."""
    doc = re.sub(r"(?s)<figure.*?</figure>", " ", doc)
    out = []
    for p in re.findall(r'(?s)<p[^>]*id="%s\.[^"]*"[^>]*>(.*?)</p>' % re.escape(sid), doc):
        s = [x for x in sentences(to_text(p)) if n_words(x)]
        if s:
            out.append(s)
    return out


def intro(doc):
    sec = re.search(r'(?s)<section[^>]*id="S1"[^>]*>.*?(?=<section[^>]*id="S2")', doc).group(0)
    sec = re.sub(r"(?s)<figure.*?</figure>", " ", sec)
    out = [sentences(to_text(p)) for p in re.findall(r'(?s)<p[^>]*class="ltx_p"[^>]*>(.*?)</p>', sec)
           if len(to_text(p).split()) > 3]
    return out


def lengths(paras):
    n = [n_words(s) for p in paras for s in p]
    return {"sents": len(n), "words": sum(n), "mean": round(st.mean(n), 1), "max": max(n),
            "short": round(100 * sum(x <= SHORT for x in n) / len(n)),
            "long": round(100 * sum(x >= LONG for x in n) / len(n))}


def praise(paras):
    s = " ".join(x for p in paras for x in p)
    k = len(re.findall(PRAISE, s))
    return {"praise": k, "praise_per_1000": round(1000 * k / n_words(s))}


def style(paras):
    s = [x for p in paras for x in p]
    pct = lambda pat: round(100 * sum(bool(re.search(pat, x)) for x in s) / len(s))
    return {**lengths(paras), "signpost": pct(SIGNPOST), "purpose": pct(PURPOSE), "praise": pct(PRAISE)}


def rhythm(groups, label):
    """Mỗi cột một câu; groups = [(tên nhóm, [số từ])]."""
    bar, gap, pg, h, k = 14, 4, 22, 104, 2.0
    x, bars, marks = 4, [], []
    for name, ns in groups:
        a = x
        for j, n in enumerate(ns, 1):
            c = "short" if n <= SHORT else "long" if n >= LONG else "mid"
            bh = n * k
            bars.append(f'<rect class="r-{c}" x="{x}" y="{h - bh + 14:.0f}" width="{bar}" height="{bh:.0f}" rx="2">'
                        f"<title>{name}.{j}: {n} từ</title></rect>"
                        f'<text class="r-num" x="{x + bar / 2}" y="{h - bh + 10:.0f}" text-anchor="middle">{n}</text>')
            x += bar + gap
        marks.append(f'<text class="r-label" x="{(a + x - gap) / 2:.0f}" y="{h + 29}" text-anchor="middle">{name}</text>')
        x += pg
    w = x - pg + 4
    return (f'<div class="rhythm"><svg viewBox="0 0 {w} {h + 34}" width="{w}" role="img" '
            f'aria-label="{label}">{"".join(bars)}{"".join(marks)}</svg></div>\n')


def strips(me, others):
    """Bốn dải chấm: 13 paper đoạt giải (xám) và EDWARD-NMT (nổi)."""
    rows = [("max", "Câu dài nhất (từ)", 60), ("words", "Độ dài introduction (từ)", 1800),
            ("signpost", "Câu mở bằng từ nối (%)", 70), ("praise", "Câu có từ khen (%)", 70)]
    w, x0, x1, rh = 336, 10, 326, 66  # vừa màn hình điện thoại
    out = []
    for i, (key, title, top) in enumerate(rows):
        assert max([me[key]] + [m[key] for _, m in others]) <= top, key  # không để chấm rơi ra ngoài trục
        y = i * rh
        px = lambda v: x0 + (x1 - x0) * v / top
        out.append(f'<text class="s-title" x="{x0}" y="{y + 16}">{title}</text>'
                   f'<line class="s-axis" x1="{x0}" x2="{x1}" y1="{y + 38}" y2="{y + 38}"/>'
                   f'<text class="r-label" x="{x0}" y="{y + 56}">0</text>'
                   f'<text class="r-label" x="{x1}" y="{y + 56}" text-anchor="end">{top}</text>')
        for name, m in others:
            out.append(f'<circle class="s-dot" cx="{px(m[key]):.1f}" cy="{y + 38}" r="5"><title>{html.escape(name)}: {m[key]}</title></circle>')
        out.append(f'<circle class="s-me" cx="{px(me[key]):.1f}" cy="{y + 38}" r="7"><title>EDWARD-NMT: {me[key]}</title></circle>'
                   f'<text class="s-val" x="{px(me[key]):.1f}" y="{y + 58}" text-anchor="middle">{me[key]}</text>')
    return (f'<div class="rhythm"><svg viewBox="0 0 {w} {len(rows) * rh}" width="{w}" role="img" '
            f'aria-label="So introduction của EDWARD-NMT với 13 paper đoạt giải">{"".join(out)}</svg></div>\n')


def main():
    doc = load(PAPER)
    secs = {name: section(doc, sid) for sid, name in SECTIONS}
    me = style(intro(doc))
    papers = json.loads((ROOT / "data/award_papers.json").read_text())
    others = [(p["short"], style(intro(load(p["arxiv"])))) for p in papers]
    data = {"paper": PAPER,
            "abstract": [n_words(s) for p in secs["Abstract"] for s in p],
            "intro": [[n_words(s) for s in p] for p in secs["Introduction"]],
            "sections": {k: {**lengths(v), **praise(v)} for k, v in secs.items()},
            "intro_style": me, "award_intros": dict(others)}
    (ROOT / "data/metrics.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")

    sn = ROOT / "snippets"
    sn.mkdir(exist_ok=True)
    (sn / "nhip-abstract.html").write_text(rhythm([(f"A{i}", [n]) for i, n in enumerate(data["abstract"], 1)],
                                                  "Số từ mỗi câu trong abstract"))
    it = data["intro"]
    (sn / "nhip-intro.html").write_text(rhythm([(f"I{i}", ns) for i, ns in enumerate(it[:4], 1)]
                                               + [("Đóng góp", [n for p in it[4:] for n in p])],
                                               "Số từ mỗi câu trong introduction"))
    (sn / "so-13.html").write_text(strips(me, others))
    t = ["| Mục | Số câu | Từ mỗi câu | Câu dài nhất | Câu ≤12 từ | Câu ≥35 từ |", "|---|--:|--:|--:|--:|--:|"]
    t += [f'| {k} | {v["sents"]} | {v["mean"]:.0f} | {v["max"]} | {v["short"]}% | {v["long"]}% |'
          for k, v in data["sections"].items()]
    (sn / "theo-muc.md").write_text("\n".join(t) + "\n")
    t = ["| Mục | Số từ khen | Trên mỗi 1.000 từ |", "|---|--:|--:|"]
    t += [f'| {k} | {v["praise"]} | {v["praise_per_1000"]} |'
          for k, v in sorted(data["sections"].items(), key=lambda kv: -kv[1]["praise_per_1000"])]
    (sn / "tu-khen.md").write_text("\n".join(t) + "\n")
    t = ["| Introduction | Số từ | Câu dài nhất | Từ nối đầu câu | Mở bằng *To...* | Từ khen |", "|---|--:|--:|--:|--:|--:|"]
    t += [f'| {n} | {m["words"]} | {m["max"]} | {m["signpost"]}% | {m["purpose"]}% | {m["praise"]}% |'
          for n, m in [("**EDWARD-NMT**", me)] + others]
    (sn / "so-13.md").write_text("\n".join(t) + "\n")
    print(json.dumps({k: data[k] for k in ("abstract", "intro", "sections", "intro_style")}, ensure_ascii=False))
    for k in ("max", "words", "signpost", "purpose", "praise", "mean"):
        print(k, me[k], sorted(m[k] for _, m in others))


if __name__ == "__main__":
    main()

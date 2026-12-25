# -*- coding: utf-8 -*-
"""Thêm 12 chủ đề "Gia sư 200 từ" vào data/zh.json (chạy lại được, không nhân đôi).

    python3 tools/add_tutor_topics.py           # kiểm tra + ghi data/zh.json
    python3 tools/add_tutor_topics.py --check   # chỉ kiểm tra
"""
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tutor200_data import TOPICS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ZH = ROOT / "data" / "zh.json"
CAT = "tutor"
FIRST_POS = 291
TOPIC_IDS = {t["id"] for t in TOPICS}


def strip_tone(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", s.lower().replace("ü", "u"))


def norm_tone(s):
    s = unicodedata.normalize("NFC", s.lower())
    return re.sub(r"[^a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]", "", s)


# Chữ đa âm mà pypinyin đoán sai trong đúng các câu này (đã kiểm tay: 长 = cháng "dài", 行 = xíng "được")
SKIP_SENTENCES = {"这条路很长。", "星期六晚上，行吗？"}
ALIAS = {"shuí": "shéi"}


def split_given(given_base_syllables, given):
    """Cắt chuỗi pinyin viết tay thành từng âm tiết theo danh sách âm tiết (không dấu) của pypinyin."""
    letters = re.findall(r"[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+", given.lower())
    flat = "".join(letters)
    out, pos = [], 0
    for base in given_base_syllables:
        n = len(base)
        out.append(flat[pos:pos + n])
        pos += n
    return out


def check_pinyin(hanzi, given, where, problems, notes):
    """So pinyin viết tay với pypinyin.
    - Lệch chữ cái = lỗi.
    - Lệch dấu thanh = ghi chú, trừ thanh nhẹ, biến điệu 一/不 và 儿 hóa (đã chấp nhận)."""
    from pypinyin import pinyin, Style
    if hanzi in SKIP_SENTENCES:
        return
    erhua = "儿" in hanzi
    chars = "".join(c for c in hanzi if "\u4e00" <= c <= "\u9fff")
    auto = [ALIAS.get(x[0], x[0]) for x in pinyin(chars, style=Style.TONE, heteronym=False)]
    auto_base = [strip_tone(a) for a in auto]
    if erhua:
        # 儿 hóa: âm tiết cuối "r" dính vào âm trước nên bỏ 儿 khỏi danh sách tự động
        kept = [(a, b) for a, b, c in zip(auto, auto_base, chars) if c != "儿"]
        auto, auto_base = [k[0] for k in kept], [k[1] for k in kept]
        given_tokens = [re.sub(r"(?<=[^e])r(?=\W|$)", "", t) if re.search(r"[^e]r$", t) else t
                        for t in re.findall(r"[^\W\d_]+", given)]
        given_flat = "".join(given_tokens)
    else:
        given_flat = "".join(re.findall(r"[^\W\d_]+", given))
    if "".join(auto_base) != strip_tone(given_flat):
        problems.append(f"{where}: {hanzi} | tay={given} | auto={''.join(auto)}")
        return
    sylls = split_given(auto_base, given_flat)
    for a, g in zip(auto, sylls):
        if norm_tone(a) == norm_tone(g):
            continue
        if strip_tone(g) == g.lower() and not any(ord(ch) > 127 for ch in g):
            continue  # thanh nhẹ
        if a in ("yī", "bù") and strip_tone(g) in ("yi", "bu"):
            continue  # biến điệu 一/不
        notes.append(f"{where}: {hanzi} | âm {g} (tay) khác {a} (auto)")


def parse_words(topic):
    out = []
    for ln in topic["words"].strip().splitlines():
        p = ln.split("|")
        if len(p) != 8:
            raise ValueError(f"Sai số cột ({len(p)}): {ln[:60]}")
        out.append(dict(zip(("w", "r", "m", "use", "tip", "ex", "exr", "exm"), p)))
    return out


def parse_dialog(topic):
    title, body = topic["dialog"]
    lines = []
    for ln in body.strip().splitlines():
        p = ln.split("|")
        if len(p) != 4:
            raise ValueError(f"Sai số cột hội thoại ({len(p)}): {ln[:60]}")
        lines.append(dict(zip(("s", "t", "r", "m"), p)))
    return title, lines


def make_quiz(tid, words, rng):
    picks = rng.sample(words, 5)
    quiz = []
    for i, w in enumerate(picks):
        others = rng.sample([x for x in words if x["w"] != w["w"]], 2)
        opts = [w] + others
        rng.shuffle(opts)
        quiz.append({
            "id": f"qt{tid}-{i}",
            "q": f"Từ nào có nghĩa là «{w['m']}»?",
            "o": [x["w"] for x in opts],
            "r": [x["r"] for x in opts],
            "a": opts.index(w),
            "why": f"{w['w']} ({w['r']}) = {w['m']}. {w['use']}.",
        })
    return quiz


def make_fill(title, lines, words, rng):
    """Khoét ô trống: chọn 3 câu có chứa từ của chủ đề, thêm 2 từ gây nhiễu."""
    cand = []
    for i, ln in enumerate(lines):
        hits = [w for w in words if w["w"] in ln["t"]]
        if hits:
            cand.append((i, max(hits, key=lambda w: len(w["w"]))))
    rng.shuffle(cand)
    chosen = dict(sorted(cand[:3]))
    texts, rs, ms = [], [], []
    for i, ln in enumerate(lines):
        t = ln["t"]
        if i in chosen:
            w = chosen[i]
            pool = [x["w"] for x in words if x["w"] not in t and x["w"] != w["w"]]
            opts = [w["w"]] + rng.sample(pool, 2)
            t = t.replace(w["w"], "[[" + "|".join(opts) + "]]", 1)
        who = ln["s"]
        texts.append(f"{who}：{t}")
        rs.append(f"{who}: {ln['r']}")
        ms.append(f"{who}: {ln['m']}")
    return {"title": title, "text": "\n".join(texts), "r": "\n".join(rs), "trans": " / ".join(ms)}


def main(check_only=False):
    problems, notes = [], []
    seen = {}
    total = 0
    topics = []
    for n, t in enumerate(TOPICS):
        words = parse_words(t)
        total += len(words)
        for w in words:
            if w["w"] in seen:
                problems.append(f"Trùng từ {w['w']} ở {t['id']} và {seen[w['w']]}")
            seen[w["w"]] = t["id"]
            check_pinyin(w["w"], w["r"], f"{t['id']} từ", problems, notes)
            check_pinyin(w["ex"], w["exr"], f"{t['id']} ví dụ {w['w']}", problems, notes)
            if not any(c in w["ex"] for c in w["w"]):
                problems.append(f"{t['id']} ví dụ không chứa từ {w['w']}: {w['ex']}")
            if w["w"] not in w["ex"]:
                notes.append(f"{t['id']} ví dụ không chứa nguyên từ {w['w']}: {w['ex']}")
        dtitle, dlines = parse_dialog(t)
        for j, ln in enumerate(dlines):
            check_pinyin(ln["t"], ln["r"], f"{t['id']} hội thoại {j}", problems, notes)
        rng = random.Random(int(t["id"]))
        vocab = []
        for i, w in enumerate(words):
            vocab.append({
                "id": f"wt{t['id']}-{i}", "w": w["w"], "r": w["r"], "m": w["m"],
                "d": f"{w['use']} · 💡 {w['tip']}",
                "ex": w["ex"], "exr": w["exr"], "exm": w["exm"],
            })
        voices = ("m1", "f1")
        speakers = {}
        speak_lines = []
        for ln in dlines:
            v = speakers.setdefault(ln["s"], voices[len(speakers) % 2])
            speak_lines.append({"s": ln["s"], "t": ln["t"], "r": ln["r"], "m": ln["m"], "v": v})
        fill = make_fill(dtitle, dlines, words, rng)
        topics.append({
            "id": t["id"], "pos": FIRST_POS + n, "title": t["title"], "sub": t["sub"],
            "phase": f"Gia sư 200 từ · Tuần {t['week']} · {t['group']}",
            "vocab": vocab, "quiz": make_quiz(t["id"], words, rng),
            "speak": [{"id": f"st{t['id']}-0", "title": dtitle, "lines": speak_lines}],
            "coach": [], "fill": fill, "gram": [], "catPos": n + 1, "category": CAT,
            "level": "Gia sư", "fills": [fill], "lessons": [],
        })
    print(f"{len(TOPICS)} chủ đề, {total} từ")
    print(f"LỖI: {len(problems)}")
    for p in problems:
        print("  ✗", p)
    print(f"Ghi chú (khác dấu thanh/biến điệu, cần mắt người xem): {len(notes)}")
    for p in notes:
        print("  ·", p)
    if problems or check_only:
        return 1 if problems else 0
    if total != 200:
        print(f"Cần đúng 200 từ, đang có {total}")
        return 1
    raw = ZH.read_text(encoding="utf-8")
    d = json.loads(raw)
    d["topics"] = [x for x in d["topics"] if x["id"] not in TOPIC_IDS] + topics
    ZH.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("Đã ghi", ZH)
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))

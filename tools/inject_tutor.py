# -*- coding: utf-8 -*-
"""Chèn module "Gia sư" (tools/tutor_module.js) vào index.html. Chạy lại được, không nhân đôi.

    python3 tools/inject_tutor.py            # sửa index.html tại chỗ
build_app.py cũng gọi inject() sau khi sinh index.html.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BEGIN, END = "// <TUTOR-MODULE>", "// </TUTOR-MODULE>"
ANCHOR = "// ===== Khởi động ====="


def inject(html: str) -> str:
    module = (ROOT / "tools" / "tutor_module.js").read_text(encoding="utf-8")
    roleplay = json.loads((ROOT / "tools" / "tutor_roleplay.json").read_text(encoding="utf-8"))
    module = module.replace("/*__ROLEPLAYS__*/[]", json.dumps(roleplay, ensure_ascii=False, separators=(",", ":")))
    if BEGIN in html:
        a, b = html.index(BEGIN), html.index(END) + len(END)
        html = html[:a].rstrip("\n") + "\n" + html[b:].lstrip("\n")
    if "function langSwitchBase()" not in html:
        if html.count("function langSwitch() {") != 1:
            raise ValueError("Không tìm thấy đúng 1 hàm langSwitch()")
        html = html.replace("function langSwitch() {", "function langSwitchBase() {")
    if html.count(ANCHOR) != 1:
        raise ValueError("Không tìm thấy mốc khởi động")
    return html.replace(ANCHOR, BEGIN + "\n" + module.rstrip("\n") + "\n" + END + "\n\n" + ANCHOR)


if __name__ == "__main__":
    p = ROOT / "index.html"
    p.write_text(inject(p.read_text(encoding="utf-8")), encoding="utf-8")
    print("Đã chèn module Gia sư vào", p)

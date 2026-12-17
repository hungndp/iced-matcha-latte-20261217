"""Write the iced matcha latte recipe entry (gate: 1-500 characters)."""

import os
from pathlib import Path

ENTRY = """冰抹茶拿铁（1杯，350毫升杯）
配料：仪式级抹茶4克、75℃水60克、约4℃冷牛奶180克、蜂蜜或糖浆12克、冰块100克。比例抹茶∶水∶奶＝1∶15∶45，不含冰共256克。
1.抹茶过筛入碗，先加20克水调成无颗粒浓浆，再加余40克水。
2.茶筅贴碗底以M形快速刷20—30秒，至表面细沫；趁温拌入甜味剂至化开。无茶筅可用小打蛋器，但泡沫较粗。
3.杯中放冰，倒入冷牛奶；将抹茶沿冰面或勺背缓缓淋入，形成上绿下白分层，饮前搅匀。
关键一招：水温75℃而非沸水——太烫发苦，太凉结块；4克配180克奶，茶香足而不涩。
结块是未过筛或一次加水太多，分层消失是倒太快。冰会稀释，10分钟内喝完最浓。含咖啡因，晚间慎饮；热水防烫。称量误差控制在抹茶±0.5克、液体±5克。"""


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-500")
    text.encode("utf-8")  # must be UTF-8 encodable
    # Ratio arithmetic must stay consistent: 4 g matcha, 60 g water, 180 g milk.
    assert 60 == 4 * 15 and 180 == 4 * 45 and 4 + 60 + 180 + 12 == 256
    for marker in ("仪式级抹茶4克", "75℃水60克", "冷牛奶180克", "12克", "M形", "分层"):
        if marker not in text:
            raise ValueError(f"missing required recipe element: {marker}")


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    readback = path.read_text(encoding="utf-8")
    if readback != ENTRY:
        raise RuntimeError("readback does not match entry text")
    validate(readback)
    print(f"wrote {len(readback)} characters to {path}")


if __name__ == "__main__":
    main()

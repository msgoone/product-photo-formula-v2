import os

ENTRY = (
    "FORMULA (fill 5 slots): 1:1 studio photo, [1 PRODUCT+material+color+size], "
    "centered filling 85% frame, 8% margin, on [2 seamless matte COLOR sweep], "
    "[3 ANGLE eye-level/30-degree three-quarter/top-down], 100mm macro f/11, "
    "[4 softbox 45-degree left] + white bounce right, soft contact shadow, "
    "true color, label tack-sharp, [5 STYLE clean/premium/flat-lay]. "
    "FIXES: glossy/transparent -> black side cards, no glare; dark -> pale sweep "
    "+ rim light; pale -> mid-gray sweep. Never alter shape/logo/label/count; "
    "no props, people, added text, watermark. EXAMPLE: 1:1 studio photo, matte "
    "sage ceramic mug 350ml, handle right, centered filling 85%, warm-white sweep, "
    "30-degree three-quarter, 100mm f/11, softbox left, bounce right, soft "
    "shadow, clean style."
)


def main():
    words = len(ENTRY.split())
    assert 1 <= words < 120, words
    assert len(ENTRY) + 1 <= 780, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"{words} words, {len(ENTRY)} chars")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""把 alterations/ 逐張放大圖合成一張「長條狀 PNG」（替代原本的合併 PDF）。

用法：
    .venv/bin/python3 tools/make_alteration_strip.py [輸出目錄]

設計：
- **影像本身不動**：直接讀既有 PNG，不縮放、不修圖、不改對比（與 README 的承諾一致）。
- 每張上方加一條**說明帶**（白底、黑字，用 Noto Sans CJK），只標「編號｜印刷頁｜PDF 頁｜記號事實」，
  說明帶是另加的，不是掃描內容的一部分。
- 各張寬度不同 → 置中排列；每張之間留白＋一條淺灰分隔線。
- 順序與原本合併 PDF 相同：01–17，最後接 12 的標註版與 12b 細節圖。
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo 根目錄
if len(sys.argv) > 1:
    OUT = os.path.abspath(sys.argv[1])
SRC = os.path.join(OUT, "alterations")
FONT_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

# (檔名, 說明文字)
ITEMS = [
    ("01_pv_pdf20_infringement.png", "01｜印刷頁 v｜PDF p20｜補漏字母（caret＋手寫 n）"),
    ("02_p17_pdf51_environment.png", "02｜印刷頁 17｜PDF p51｜補漏字母（caret＋手寫 n，同頁 2 處）"),
    ("03_p18_pdf52_environment_standards.png", "03｜印刷頁 18｜PDF p52｜補漏字母（enviro^mental ×3、sta^ndards ×1，共 4 處）"),
    ("04_p63_pdf98_are_referred.png", "04｜印刷頁 63｜PDF p98｜刪字（語意層級）：劃掉 are、referred 末三字母 red"),
    ("05_p87_pdf122_environment.png", "05｜印刷頁 87｜PDF p122｜補漏字母（caret＋手寫 on）"),
    ("06_p89_pdf124_sulphur.png", "06｜印刷頁 89｜PDF p124｜換字母：e 劃去、補 u（sulphur）"),
    ("07_p92_pdf127_envir_notes.png", "07｜印刷頁 92｜PDF p127｜補漏字母（註腳 76、77 各 caret＋手寫 n）"),
    ("08_p97_pdf133_constitutes.png", "08｜印刷頁 97｜PDF p133｜補漏字母（caret＋手寫 s）"),
    ("09_p172_pdf209_exporter_s.png", "09｜印刷頁 172｜PDF p209｜刪字母（劃掉字尾 s）"),
    ("10_p177_pdf214_practices.png", "10｜印刷頁 177｜PDF p214｜加字後當場自行劃銷（淨效果＝未改）"),
    ("11_p187_pdf224_federal_trade.png", "11｜印刷頁 187｜PDF p224｜Federal 橫劃＋下方手寫 Int'l 亦劃掉＋小三角恢復記號＋caret＋手寫 a"),
    ("12_p188_pdf225_160days.png", "12｜印刷頁 188｜PDF p225｜手寫「160 days」（位於流程圖空白帶）"),
    ("13_p216_pdf254_producers.png", "13｜印刷頁 216｜PDF p254｜刪 producers＋下方小三角（恢復記號）"),
    ("14_p230_pdf268_bumping_injury.png", "14｜印刷頁 230｜PDF p268｜換字（法律術語）：Bumping → Injury"),
    ("15_p237_pdf275_certain.png", "15｜印刷頁 237｜PDF p275｜補漏字母（certin → certain）"),
    ("16a_p299_pdf340_primary_aim.png", "16a｜印刷頁 299｜PDF p340｜未完成 caret（primary aim 處，無字）"),
    ("16b_p299_pdf340_source.png", "16b｜印刷頁 299｜PDF p340｜未完成 caret（source 處，無字）"),
    ("17_p303_pdf344_environment.png", "17｜印刷頁 303｜PDF p344｜補漏字母（caret＋手寫 n）"),
    ("12_p188_pdf225_160days_marked.png", "12（標註版：後加紅框／英文標籤，僅為指位置）｜印刷頁 188｜PDF p225"),
    ("12b_p188_pdf225_160days_detail.png", "12b（細節圖：600 dpi 緊貼手寫處）｜印刷頁 188｜PDF p225｜手寫 160 days"),
]

FONT_SIZE = 34
BAND = 62          # 說明帶高度
GAP = 26           # 圖與圖之間的留白
SIDE = 40          # 左右留白
SEP = 200  # 灰階分隔線


def load(path):
    im = Image.open(path)
    return im.convert("L") if im.mode == "L" else im.convert("RGB")


def main():
    try:
        font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    except OSError:
        font = ImageFont.load_default(size=FONT_SIZE)

    images = []
    for name, label in ITEMS:
        p = os.path.join(SRC, name)
        if not os.path.exists(p):
            raise SystemExit(f"缺檔：{p}")
        images.append((load(p), label, name))

    width = max(im.width for im, _, _ in images) + 2 * SIDE
    height = sum(BAND + im.height + GAP for im, _, _ in images) + SIDE

    canvas = Image.new("RGB", (width, height), (255, 255, 255))
    draw = ImageDraw.Draw(canvas)

    y = SIDE // 2
    for im, label, name in images:
        draw.text((SIDE, y + 6), label, font=font, fill=(0, 0, 0))
        y += BAND
        x = (width - im.width) // 2
        canvas.paste(im.convert("RGB"), (x, y))
        y += im.height
        draw.line([(SIDE, y + GAP // 2), (width - SIDE, y + GAP // 2)], fill=(SEP, SEP, SEP), width=2)
        y += GAP

    out = os.path.join(SRC, "handwritten-marks-all.png")
    canvas.save(out, optimize=True)
    print(f"{out}: {canvas.width}x{canvas.height} {os.path.getsize(out)//1024} KB / {len(images)} 張")


if __name__ == "__main__":
    main()

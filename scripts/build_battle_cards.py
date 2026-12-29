"""生成康軒四上社會 4-3《現代的節日》28 份 A4 可剪裁對戰實體閃卡 PDF。"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FONT_REG = "MSJH"
FONT_BOLD = "MSJH_B"

pdfmetrics.registerFont(TTFont(FONT_REG, r"C:\Windows\Fonts\msjh.ttc", subfontIndex=0))
pdfmetrics.registerFont(TTFont(FONT_BOLD, r"C:\Windows\Fonts\msjhbd.ttc", subfontIndex=0))

CATEGORIES = {
    "stage": {"name": "人生不同階段", "color": colors.HexColor("#B45309"), "bg": colors.HexColor("#FEF3C7")},
    "job": {"name": "各行各業", "color": colors.HexColor("#1D4ED8"), "bg": colors.HexColor("#DBEAFE")},
    "nation": {"name": "國家重要的節日", "color": colors.HexColor("#B91C1C"), "bg": colors.HexColor("#FEE2E2")},
    "culture": {"name": "與外來文化相關", "color": colors.HexColor("#6D28D9"), "bg": colors.HexColor("#EDE9FE")},
    "issue": {"name": "與議題相關", "color": colors.HexColor("#047857"), "bg": colors.HexColor("#D1FAE5")},
}

# 20 張閃卡（100% 對齊康軒四上社會 4-3 課本 P.86-97 與習作 P.32-38）
FESTIVALS = [
    {"name": "兒童節", "deck": "基礎", "source": "課本 P.86", "date": "國曆 4 月 4 日", "cat": "stage", "power": 2, "rps": "石頭", "meaning": "專屬於兒童的節日，學校舉辦歡慶活動，表達對兒童的關懷。", "tip": "4 月 4 日是我國兒童節。"},
    {"name": "青年節", "deck": "基礎", "source": "課本 P.86", "date": "國曆 3 月 29 日", "cat": "stage", "power": 2, "rps": "剪刀", "meaning": "激勵青年專心學習、發揮所長，表達社會對青年的期許。", "tip": "青年是國家的棟梁。"},
    {"name": "母親節", "deck": "基礎", "source": "課本 P.87・習作 P.32", "date": "5 月第二個星期日", "cat": "stage", "power": 3, "rps": "布", "meaning": "美國安娜發起。透過奉茶、做家事感謝母親辛勞與敬愛。", "tip": "每年 5 月第二個星期日。"},
    {"name": "父親節", "deck": "基礎", "source": "課本 P.87・習作 P.32", "date": "國曆 8 月 8 日", "cat": "stage", "power": 2, "rps": "石頭", "meaning": "美國杜德夫人發起；我國取「爸爸」諧音訂於 8 月 8 日。", "tip": "8 月 8 日取「爸爸」諧音。"},
    {"name": "警察節", "deck": "基礎", "source": "課本 P.88・習作 P.33", "date": "國曆 6 月 15 日", "cat": "job", "power": 2, "rps": "剪刀", "meaning": "紀念 1953 年《警察法》公布施行，感謝警察維持社會治安。", "tip": "6 月 15 日感謝警察辛勞。"},
    {"name": "教師節", "deck": "基礎", "source": "課本 P.88・習作 P.33", "date": "國曆 9 月 28 日", "cat": "job", "power": 3, "rps": "布", "meaning": "紀念至聖先師孔子誕辰，寫卡片慰勞老師細心教導的辛勞。", "tip": "9 月 28 日孔子誕辰。"},
    {"name": "開國紀念日", "deck": "基礎", "source": "課本 P.89・習作 P.34", "date": "國曆 1 月 1 日", "cat": "nation", "power": 3, "rps": "石頭", "meaning": "1912 年孫中山就任臨時大總統，參加升旗了解建國歷史。", "tip": "1 月 1 日又稱元旦。"},
    {"name": "和平紀念日", "deck": "基礎", "source": "課本 P.89", "date": "國曆 2 月 28 日", "cat": "nation", "power": 2, "rps": "剪刀", "meaning": "國家重要歷史紀念日，提醒我們了解歷史並珍惜安定生活。", "tip": "三大國家重要節日之一。"},
    {"name": "國慶日", "deck": "基礎", "source": "課本 P.89", "date": "國曆 10 月 10 日", "cat": "nation", "power": 3, "rps": "布", "meaning": "紀念武昌起義等重要歷史，有表演、遊行與煙火，珍惜安定。", "tip": "10 月 10 日雙十節。"},
    {"name": "潑水節", "deck": "基礎", "source": "課本 P.90・習作 P.35", "date": "4 月中旬 (4/13~16)", "cat": "culture", "power": 2, "rps": "石頭", "meaning": "東南亞新年習俗，互相潑水象徵淨化、清除厄運與祝福。", "tip": "潑水代表祝福，不是吵架！"},
    {"name": "耶誕節", "deck": "基礎", "source": "課本 P.91", "date": "國曆 12 月 25 日", "cat": "culture", "power": 2, "rps": "剪刀", "meaning": "基督教慶祝耶穌誕生，透過參與活動學習欣賞與尊重多元文化。", "tip": "尊重不同文化特色。"},
    {"name": "世界地球日", "deck": "基礎", "source": "課本 P.92", "date": "國曆 4 月 22 日", "cat": "issue", "power": 3, "rps": "布", "meaning": "重視環境保護：臺灣淨灘、匈牙利自行車遊行、印度校園推廣。", "tip": "4 月 22 日愛護地球。"},
    {"name": "世界閱讀日", "deck": "基礎", "source": "課本 P.93", "date": "國曆 4 月 23 日", "cat": "issue", "power": 2, "rps": "石頭", "meaning": "推廣閱讀素養與書本版權，舉辦故事導讀、舊書交換活動。", "tip": "4 月 23 日推廣閱讀與版權。"},
    {"name": "勞動節", "deck": "進階", "source": "課本 P.88・習作 P.32", "date": "國曆 5 月 1 日", "cat": "job", "power": 2, "rps": "剪刀", "meaning": "國際勞動者同盟在法國提議訂定，感謝各行各業勞工付出。", "tip": "5 月 1 日感謝勞工。"},
    {"name": "國際母語日", "deck": "進階", "source": "習作 P.36-37", "date": "國曆 2 月 21 日", "cat": "issue", "power": 2, "rps": "布", "meaning": "聯合國 1999 年提出，鼓勵使用閩南、客、原民等母語避免消失。", "tip": "2 月 21 日保護母語。"},
    {"name": "世界洗手日", "deck": "進階", "source": "習作 P.36", "date": "國曆 10 月 15 日", "cat": "issue", "power": 1, "rps": "石頭", "meaning": "聯合國 2008 年號召推動洗手運動，提醒正確洗手遠離疾病。", "tip": "10 月 15 日肥皂勤洗手。"},
    {"name": "國際移民日(移民節)", "deck": "進階", "source": "習作 P.37", "date": "國曆 12 月 18 日", "cat": "issue", "power": 2, "rps": "剪刀", "meaning": "我國 2011 年訂為移民節，向不同國家的親友表達尊重與關心。", "tip": "12 月 18 日友善包容。"},
    {"name": "國際不打小孩日", "deck": "進階", "source": "習作 P.38", "date": "國曆 4 月 30 日", "cat": "issue", "power": 2, "rps": "布", "meaning": "宣揚反體罰兒童人權觀念，看到同學遭體罰時主動關懷。", "tip": "4 月 30 日反體罰護人權。"},
    {"name": "捷克的兒童節", "deck": "進階", "source": "課本 P.94-97", "date": "國曆 6 月 1 日", "cat": "stage", "power": 3, "rps": "石頭", "meaning": "捷克各地舉辦盛大活動讓兒童參與，喚醒對兒童權益的重視。", "tip": "捷克兒童節是 6 月 1 日！"},
    {"name": "新加坡的兒童節", "deck": "進階", "source": "課本 P.94-97", "date": "10 月第一個星期五", "cat": "stage", "power": 3, "rps": "剪刀", "meaning": "當天兒童與家長都放假一天外出踏青，增進家庭親子關係。", "tip": "家長與兒童同放假！"},
]

PAGE_W, PAGE_H = A4  # 210mm x 297mm
COLS = 2
ROWS = 5
CARD_W = 88 * mm
CARD_H = 50 * mm
MARGIN_X = (PAGE_W - COLS * CARD_W) / 2   # 17mm
TOP_Y = PAGE_H - 22 * mm                  # 上方留 22mm 放頁眉


def wrap_text(c, text, font_name, font_size, max_width):
    """依最大寬度進行中文自動換行，並處理避頭點（避免句號/逗號單獨掉到下一行）。"""
    no_start = set("。，、；：！？）」』】")
    lines = []
    cur = ""
    for ch in text:
        if c.stringWidth(cur + ch, font_name, font_size) <= max_width or ch in no_start:
            cur += ch
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def draw_header(c, student_label, page_label):
    c.setFont(FONT_BOLD, 10)
    c.setFillColor(colors.HexColor("#1E293B"))
    c.drawString(MARGIN_X, PAGE_H - 13 * mm, f"康軒四上社會 4-3《現代的節日》剪裁對戰閃卡 ｜ {student_label}")
    c.setFont(FONT_REG, 9)
    c.setFillColor(colors.HexColor("#475569"))
    c.drawRightString(PAGE_W - MARGIN_X, PAGE_H - 13 * mm, page_label)
    c.setFont(FONT_REG, 8)
    c.drawString(MARGIN_X, 9 * mm, "對戰玩法：兩人同時出牌，先搶答出「國曆日期＋五大分類」者勝；若都答對，比卡片右下角「★戰力」或「猜拳」決定勝負！")


def draw_card_front(c, x, y, item, idx):
    # 外框虛線（剪裁線）
    c.saveState()
    c.setDash(3, 3)
    c.setStrokeColor(colors.HexColor("#94A3B8"))
    c.setLineWidth(0.8)
    c.rect(x, y, CARD_W, CARD_H)
    c.restoreState()

    # 內框卡片圓角
    pad = 2.5 * mm
    ix, iy, iw, ih = x + pad, y + pad, CARD_W - 2 * pad, CARD_H - 2 * pad
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.HexColor("#CBD5E1"))
    c.setLineWidth(1)
    c.roundRect(ix, iy, iw, ih, 3 * mm, stroke=1, fill=1)

    # 頂部色條
    bar_h = 6.5 * mm
    bar_col = colors.HexColor("#1D4ED8") if item["deck"] == "基礎" else colors.HexColor("#D97706")
    c.setFillColor(bar_col)
    c.roundRect(ix, iy + ih - bar_h, iw, bar_h, 2.5 * mm, stroke=0, fill=1)
    c.rect(ix, iy + ih - bar_h, iw, bar_h / 2, stroke=0, fill=1)

    c.setFont(FONT_BOLD, 8)
    c.setFillColor(colors.white)
    c.drawString(ix + 3 * mm, iy + ih - 4.6 * mm, f"#{idx:02d} {item['deck']}牌組")
    c.setFont(FONT_REG, 7.5)
    c.drawRightString(ix + iw - 3 * mm, iy + ih - 4.6 * mm, item["source"])

    # 中央節日名稱
    title_size = 16 if len(item["name"]) <= 7 else 13.5
    c.setFont(FONT_BOLD, title_size)
    c.setFillColor(colors.HexColor("#0F172A"))
    c.drawCentredString(ix + iw / 2, iy + ih * 0.52, item["name"])

    # 題目提示區
    c.setFillColor(colors.HexColor("#F1F5F9"))
    c.roundRect(ix + 5 * mm, iy + 10.5 * mm, iw - 10 * mm, 7 * mm, 2 * mm, stroke=0, fill=1)
    c.setFont(FONT_BOLD, 8.5)
    c.setFillColor(colors.HexColor("#334155"))
    c.drawCentredString(ix + iw / 2, iy + 12.8 * mm, "搶答：國曆日期 ？  五大分類 ？")

    # 底部對戰數值（戰力 + 猜拳）
    stars = "★" * item["power"] + "☆" * (3 - item["power"])
    c.setFont(FONT_BOLD, 9)
    c.setFillColor(colors.HexColor("#D97706"))
    c.drawString(ix + 3.5 * mm, iy + 3.2 * mm, f"戰力 {stars}")

    rps_colors = {"石頭": "#EF4444", "剪刀": "#2563EB", "布": "#16A34A"}
    c.setFillColor(colors.HexColor(rps_colors[item["rps"]]))
    c.roundRect(ix + iw - 21 * mm, iy + 2.2 * mm, 17.5 * mm, 5.5 * mm, 2 * mm, stroke=0, fill=1)
    c.setFont(FONT_BOLD, 8)
    c.setFillColor(colors.white)
    c.drawCentredString(ix + iw - 12.25 * mm, iy + 3.8 * mm, f"拳：{item['rps']}")


def draw_card_back(c, x, y, item, idx):
    c.saveState()
    c.setDash(3, 3)
    c.setStrokeColor(colors.HexColor("#94A3B8"))
    c.setLineWidth(0.8)
    c.rect(x, y, CARD_W, CARD_H)
    c.restoreState()

    pad = 2.5 * mm
    ix, iy, iw, ih = x + pad, y + pad, CARD_W - 2 * pad, CARD_H - 2 * pad
    cat = CATEGORIES[item["cat"]]

    c.setFillColor(colors.white)
    c.setStrokeColor(cat["color"])
    c.setLineWidth(1.2)
    c.roundRect(ix, iy, iw, ih, 3 * mm, stroke=1, fill=1)

    # 分類頂部色條
    bar_h = 6.5 * mm
    c.setFillColor(cat["bg"])
    c.roundRect(ix, iy + ih - bar_h, iw, bar_h, 2.5 * mm, stroke=0, fill=1)
    c.setFont(FONT_BOLD, 8.5)
    c.setFillColor(cat["color"])
    c.drawString(ix + 3 * mm, iy + ih - 4.6 * mm, f"分類：{cat['name']}")
    c.setFont(FONT_REG, 7.5)
    c.drawRightString(ix + iw - 3 * mm, iy + ih - 4.6 * mm, f"#{idx:02d}")

    # 節日與日期
    c.setFont(FONT_BOLD, 10.5)
    c.setFillColor(colors.HexColor("#0F172A"))
    c.drawString(ix + 3.5 * mm, iy + ih - 12.5 * mm, item["name"])

    c.setFont(FONT_BOLD, 9.5)
    c.setFillColor(colors.HexColor("#1D4ED8"))
    c.drawRightString(ix + iw - 3.5 * mm, iy + ih - 12.5 * mm, item["date"])

    # 核心意義（自動換行，0 孤字）
    c.setFont(FONT_REG, 7.6)
    c.setFillColor(colors.HexColor("#334155"))
    lines = wrap_text(c, item["meaning"], FONT_REG, 7.6, iw - 6.5 * mm)
    ty = iy + ih - 18.2 * mm
    for line in lines[:3]:
        c.drawString(ix + 3.2 * mm, ty, line)
        ty -= 3.8 * mm

    # 記憶小撇步
    c.setFillColor(colors.HexColor("#FFFBEB"))
    c.roundRect(ix + 2.5 * mm, iy + 2.2 * mm, iw - 5 * mm, 5.8 * mm, 1.5 * mm, stroke=0, fill=1)
    c.setFont(FONT_BOLD, 7.5)
    c.setFillColor(colors.HexColor("#92400E"))
    c.drawCentredString(ix + iw / 2, iy + 4.1 * mm, f"小撇步：{item['tip']}")


def render_one_set(c, student_label):
    for half_idx in range(2):
        batch = FESTIVALS[half_idx * 10 : (half_idx + 1) * 10]
        base_num = half_idx * 10 + 1

        # 正面頁
        draw_header(c, student_label, f"第 {half_idx * 2 + 1}/4 頁（正面・長邊雙面列印對齊）")
        for i, item in enumerate(batch):
            col = i % COLS
            row = i // COLS
            x = MARGIN_X + col * CARD_W
            y = TOP_Y - (row + 1) * CARD_H
            draw_card_front(c, x, y, item, base_num + i)
        c.showPage()

        # 背面頁（左右鏡像：col 0 <-> col 1，配合 A4 長邊翻轉雙面列印！）
        draw_header(c, student_label, f"第 {half_idx * 2 + 2}/4 頁（背面・長邊雙面列印對齊）")
        for i, item in enumerate(batch):
            col = 1 - (i % COLS)  # 左右鏡像
            row = i // COLS
            x = MARGIN_X + col * CARD_W
            y = TOP_Y - (row + 1) * CARD_H
            draw_card_back(c, x, y, item, base_num + i)
        c.showPage()


def main():
    out_dir = r"g:\我的雲端硬碟\115四上期中社會複習遊戲\print_cards"
    os.makedirs(out_dir, exist_ok=True)

    # 1. 單份母版（4 頁 A4）
    single_path = os.path.join(out_dir, "4-3現代的節日_對戰閃卡_單份母版(4頁).pdf")
    c1 = canvas.Canvas(single_path, pagesize=A4)
    render_one_set(c1, "通用母版（可影印 28 份）")
    c1.save()

    # 2. 完整 28 份全套（112 頁 A4，含第 01～28 號）
    full_path = os.path.join(out_dir, "4-3現代的節日_對戰閃卡_28份全套(112頁).pdf")
    c2 = canvas.Canvas(full_path, pagesize=A4)
    for s in range(1, 29):
        render_one_set(c2, f"第 {s:02d} 號學生")
    c2.save()

    print("Generated:", single_path)
    print("Generated:", full_path)


if __name__ == "__main__":
    main()

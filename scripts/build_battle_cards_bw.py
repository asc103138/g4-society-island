"""生成康軒四上社會 4-3《現代的節日》黑白列印版（含簡易向量插圖）28 份 A4 對戰閃卡 PDF。"""

import math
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
    "stage": {"name": "人生不同階段", "tag": "階段"},
    "job": {"name": "各行各業", "tag": "職業"},
    "nation": {"name": "國家重要的節日", "tag": "國家"},
    "culture": {"name": "與外來文化相關", "tag": "文化"},
    "issue": {"name": "與議題相關", "tag": "議題"},
}

FESTIVALS = [
    {"id": "childrens_day", "name": "兒童節", "deck": "基礎", "source": "課本 P.86", "date": "國曆 4 月 4 日", "cat": "stage", "power": 2, "rps": "石頭", "meaning": "專屬於兒童的節日，學校舉辦歡慶活動，表達對兒童的關懷。", "tip": "4 月 4 日是我國兒童節。"},
    {"id": "youth_day", "name": "青年節", "deck": "基礎", "source": "課本 P.86", "date": "國曆 3 月 29 日", "cat": "stage", "power": 2, "rps": "剪刀", "meaning": "激勵青年專心學習、發揮所長，表達社會對青年的期許。", "tip": "青年是國家的棟梁。"},
    {"id": "mothers_day", "name": "母親節", "deck": "基礎", "source": "課本 P.87・習作 P.32", "date": "5 月第二個星期日", "cat": "stage", "power": 3, "rps": "布", "meaning": "美國安娜發起。透過奉茶、做家事感謝母親辛勞與敬愛。", "tip": "每年 5 月第二個星期日。"},
    {"id": "fathers_day", "name": "父親節", "deck": "基礎", "source": "課本 P.87・習作 P.32", "date": "國曆 8 月 8 日", "cat": "stage", "power": 2, "rps": "石頭", "meaning": "美國杜德夫人發起；我國取「爸爸」諧音訂於 8 月 8 日。", "tip": "8 月 8 日取「爸爸」諧音。"},
    {"id": "police_day", "name": "警察節", "deck": "基礎", "source": "課本 P.88・習作 P.33", "date": "國曆 6 月 15 日", "cat": "job", "power": 2, "rps": "剪刀", "meaning": "紀念 1953 年《警察法》公布施行，感謝警察維持社會治安。", "tip": "6 月 15 日感謝警察辛勞。"},
    {"id": "teachers_day", "name": "教師節", "deck": "基礎", "source": "課本 P.88・習作 P.33", "date": "國曆 9 月 28 日", "cat": "job", "power": 3, "rps": "布", "meaning": "紀念至聖先師孔子誕辰，寫卡片慰勞老師細心教導的辛勞。", "tip": "9 月 28 日孔子誕辰。"},
    {"id": "founding_day", "name": "開國紀念日", "deck": "基礎", "source": "課本 P.89・習作 P.34", "date": "國曆 1 月 1 日", "cat": "nation", "power": 3, "rps": "石頭", "meaning": "1912 年孫中山就任臨時大總統，參加升旗了解建國歷史。", "tip": "1 月 1 日又稱元旦。"},
    {"id": "peace_day", "name": "和平紀念日", "deck": "基礎", "source": "課本 P.89", "date": "國曆 2 月 28 日", "cat": "nation", "power": 2, "rps": "剪刀", "meaning": "國家重要歷史紀念日，提醒我們了解歷史並珍惜安定生活。", "tip": "三大國家重要節日之一。"},
    {"id": "national_day", "name": "國慶日", "deck": "基礎", "source": "課本 P.89", "date": "國曆 10 月 10 日", "cat": "nation", "power": 3, "rps": "布", "meaning": "紀念武昌起義等重要歷史，有表演、遊行與煙火，珍惜安定。", "tip": "10 月 10 日雙十節。"},
    {"id": "songkran", "name": "潑水節", "deck": "基礎", "source": "課本 P.90・習作 P.35", "date": "4 月中旬 (4/13~16)", "cat": "culture", "power": 2, "rps": "石頭", "meaning": "東南亞新年習俗，互相潑水象徵淨化、清除厄運與祝福。", "tip": "潑水代表祝福，不是吵架！"},
    {"id": "christmas", "name": "耶誕節", "deck": "基礎", "source": "課本 P.91", "date": "國曆 12 月 25 日", "cat": "culture", "power": 2, "rps": "剪刀", "meaning": "基督教慶祝耶穌誕生，透過參與活動學習欣賞與尊重多元文化。", "tip": "尊重不同文化特色。"},
    {"id": "earth_day", "name": "世界地球日", "deck": "基礎", "source": "課本 P.92", "date": "國曆 4 月 22 日", "cat": "issue", "power": 3, "rps": "布", "meaning": "重視環境保護：臺灣淨灘、匈牙利自行車遊行、印度校園推廣。", "tip": "4 月 22 日愛護地球。"},
    {"id": "book_day", "name": "世界閱讀日", "deck": "基礎", "source": "課本 P.93", "date": "國曆 4 月 23 日", "cat": "issue", "power": 2, "rps": "石頭", "meaning": "推廣閱讀素養與書本版權，舉辦故事導讀、舊書交換活動。", "tip": "4 月 23 日推廣閱讀與版權。"},
    {"id": "labor_day", "name": "勞動節", "deck": "進階", "source": "課本 P.88・習作 P.32", "date": "國曆 5 月 1 日", "cat": "job", "power": 2, "rps": "剪刀", "meaning": "國際勞動者同盟在法國提議訂定，感謝各行各業勞工付出。", "tip": "5 月 1 日感謝勞工。"},
    {"id": "mother_language_day", "name": "國際母語日", "deck": "進階", "source": "習作 P.36-37", "date": "國曆 2 月 21 日", "cat": "issue", "power": 2, "rps": "布", "meaning": "聯合國 1999 年提出，鼓勵使用閩南、客、原民等母語避免消失。", "tip": "2 月 21 日保護母語。"},
    {"id": "handwashing_day", "name": "世界洗手日", "deck": "進階", "source": "習作 P.36", "date": "國曆 10 月 15 日", "cat": "issue", "power": 1, "rps": "石頭", "meaning": "聯合國 2008 年號召推動洗手運動，提醒正確洗手遠離疾病。", "tip": "10 月 15 日肥皂勤洗手。"},
    {"id": "migrants_day", "name": "國際移民日(移民節)", "deck": "進階", "source": "習作 P.37", "date": "國曆 12 月 18 日", "cat": "issue", "power": 2, "rps": "剪刀", "meaning": "我國 2011 年訂為移民節，向不同國家的親友表達尊重與關心。", "tip": "12 月 18 日友善包容。"},
    {"id": "no_spanking_day", "name": "國際不打小孩日", "deck": "進階", "source": "習作 P.38", "date": "國曆 4 月 30 日", "cat": "issue", "power": 2, "rps": "布", "meaning": "宣揚反體罰兒童人權觀念，看到同學遭體罰時主動關懷。", "tip": "4 月 30 日反體罰護人權。"},
    {"id": "czech_childrens_day", "name": "捷克的兒童節", "deck": "進階", "source": "課本 P.94-97", "date": "國曆 6 月 1 日", "cat": "stage", "power": 3, "rps": "石頭", "meaning": "捷克各地舉辦盛大活動讓兒童參與，喚醒對兒童權益的重視。", "tip": "捷克兒童節是 6 月 1 日！"},
    {"id": "singapore_childrens_day", "name": "新加坡的兒童節", "deck": "進階", "source": "課本 P.94-97", "date": "10 月第一個星期五", "cat": "stage", "power": 3, "rps": "剪刀", "meaning": "當天兒童與家長都放假一天外出踏青，增進家庭親子關係。", "tip": "家長與兒童同放假！"},
]

PAGE_W, PAGE_H = A4
COLS = 2
ROWS = 5
CARD_W = 88 * mm
CARD_H = 50 * mm
MARGIN_X = (PAGE_W - COLS * CARD_W) / 2
TOP_Y = PAGE_H - 22 * mm


def wrap_text(c, text, font_name, font_size, max_width):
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


def draw_star(c, cx, cy, r_out, r_in, fill=0):
    p = c.beginPath()
    for i in range(10):
        ang = math.radians(90 + i * 36)
        r = r_out if i % 2 == 0 else r_in
        px, py = cx + r * math.cos(ang), cy + r * math.sin(ang)
        if i == 0:
            p.moveTo(px, py)
        else:
            p.lineTo(px, py)
    p.close()
    c.drawPath(p, stroke=1, fill=fill)


def draw_simple_icon(c, fid, cx, cy):
    """為 20 個節日繪製黑白列印清晰的簡易向量線條插圖（約 12mm x 12mm）。"""
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.white)
    c.setLineWidth(1.1)

    if fid == "childrens_day":
        # 氣球
        c.ellipse(cx - 3.6 * mm, cy - 1 * mm, cx + 3.6 * mm, cy + 5.5 * mm, stroke=1, fill=1)
        c.arc(cx - 2.2 * mm, cy + 0.5 * mm, cx + 0.5 * mm, cy + 4.2 * mm, 110, 70)
        c.line(cx, cy - 1 * mm, cx - 0.8 * mm, cy - 2.2 * mm)
        c.line(cx - 0.8 * mm, cy - 2.2 * mm, cx + 0.8 * mm, cy - 2.2 * mm)
        c.line(cx, cy - 2.2 * mm, cx - 0.5 * mm, cy - 5.5 * mm)
    elif fid == "youth_day":
        # 學士帽
        p = c.beginPath()
        p.moveTo(cx, cy + 4.5 * mm)
        p.lineTo(cx + 5.5 * mm, cy + 1.5 * mm)
        p.lineTo(cx, cy - 1.2 * mm)
        p.lineTo(cx - 5.5 * mm, cy + 1.5 * mm)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.rect(cx - 2.8 * mm, cy - 3.5 * mm, 5.6 * mm, 2.5 * mm, stroke=1, fill=1)
        c.line(cx + 4.5 * mm, cy + 1.8 * mm, cx + 4.5 * mm, cy - 3 * mm)
        c.circle(cx + 4.5 * mm, cy - 3.5 * mm, 0.8 * mm, stroke=1, fill=1)
    elif fid == "mothers_day":
        # 康乃馨
        c.line(cx, cy - 5 * mm, cx, cy + 0.5 * mm)
        c.ellipse(cx - 3 * mm, cy - 3.5 * mm, cx, cy - 1.5 * mm, stroke=1, fill=1)
        c.ellipse(cx, cy - 3 * mm, cx + 3 * mm, cy - 1 * mm, stroke=1, fill=1)
        for dx, dy in [(-2.5, 2.2), (0, 3.2), (2.5, 2.2), (-1.4, 1.2), (1.4, 1.2)]:
            c.circle(cx + dx * mm, cy + dy * mm, 1.8 * mm, stroke=1, fill=1)
    elif fid == "fathers_day":
        # 領帶
        c.rect(cx - 1.4 * mm, cy + 2.6 * mm, 2.8 * mm, 2.2 * mm, stroke=1, fill=1)
        p = c.beginPath()
        p.moveTo(cx - 1.1 * mm, cy + 2.6 * mm)
        p.lineTo(cx + 1.1 * mm, cy + 2.6 * mm)
        p.lineTo(cx + 2.2 * mm, cy - 2.5 * mm)
        p.lineTo(cx, cy - 5.2 * mm)
        p.lineTo(cx - 2.2 * mm, cy - 2.5 * mm)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
    elif fid == "police_day":
        # 警徽盾牌
        p = c.beginPath()
        p.moveTo(cx - 4.2 * mm, cy + 4.5 * mm)
        p.lineTo(cx + 4.2 * mm, cy + 4.5 * mm)
        p.lineTo(cx + 4 * mm, cy - 0.5 * mm)
        p.lineTo(cx, cy - 5 * mm)
        p.lineTo(cx - 4 * mm, cy - 0.5 * mm)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        draw_star(c, cx, cy + 0.5 * mm, 2.2 * mm, 1.0 * mm, fill=0)
    elif fid == "teachers_day":
        # 黑板與書
        c.rect(cx - 5 * mm, cy - 2.5 * mm, 10 * mm, 7 * mm, stroke=1, fill=1)
        c.line(cx - 3.5 * mm, cy + 2 * mm, cx + 2.5 * mm, cy + 2 * mm)
        c.line(cx - 3.5 * mm, cy + 0.2 * mm, cx + 3.5 * mm, cy + 0.2 * mm)
        c.line(cx - 5.5 * mm, cy - 2.5 * mm, cx + 5.5 * mm, cy - 2.5 * mm)
    elif fid == "founding_day":
        # 升旗＋太陽
        c.line(cx - 3.5 * mm, cy - 5 * mm, cx - 3.5 * mm, cy + 5 * mm)
        c.rect(cx - 3.5 * mm, cy + 1 * mm, 6.2 * mm, 3.8 * mm, stroke=1, fill=1)
        c.circle(cx - 1.8 * mm, cy + 2.9 * mm, 0.9 * mm, stroke=1, fill=0)
        c.arc(cx + 1 * mm, cy - 5 * mm, cx + 5.5 * mm, cy - 0.5 * mm, 0, 180)
    elif fid == "peace_day":
        # 和平愛心＋橄欖枝
        c.circle(cx - 2 * mm, cy + 1.5 * mm, 2.2 * mm, stroke=1, fill=1)
        c.circle(cx + 2 * mm, cy + 1.5 * mm, 2.2 * mm, stroke=1, fill=1)
        p = c.beginPath()
        p.moveTo(cx - 4.1 * mm, cy + 0.8 * mm)
        p.lineTo(cx, cy - 4.5 * mm)
        p.lineTo(cx + 4.1 * mm, cy + 0.8 * mm)
        p.close()
        c.setFillColor(colors.white)
        c.drawPath(p, stroke=1, fill=1)
    elif fid == "national_day":
        # 煙火綻放
        for a in range(0, 360, 30):
            rad = math.radians(a)
            r1 = 1.6 * mm if a % 60 == 0 else 2.2 * mm
            r2 = 5.2 * mm if a % 60 == 0 else 3.8 * mm
            c.line(cx + r1 * math.cos(rad), cy + r1 * math.sin(rad), cx + r2 * math.cos(rad), cy + r2 * math.sin(rad))
        c.circle(cx, cy, 1.0 * mm, stroke=1, fill=1)
    elif fid == "songkran":
        # 水滴與水波
        for dx, dy in [(-2.5, 1.5), (0, 3.2), (2.5, 1.5)]:
            p = c.beginPath()
            p.moveTo(cx + dx * mm, cy + (dy + 1.8) * mm)
            p.lineTo(cx + (dx + 1.2) * mm, cy + (dy - 0.5) * mm)
            p.lineTo(cx + (dx - 1.2) * mm, cy + (dy - 0.5) * mm)
            p.close()
            c.drawPath(p, stroke=1, fill=1)
        c.ellipse(cx - 4.5 * mm, cy - 4.2 * mm, cx + 4.5 * mm, cy - 1.6 * mm, stroke=1, fill=0)
    elif fid == "christmas":
        # 耶誕樹
        for dy, w in [(1.5, 3.0), (-0.5, 4.2), (-2.5, 5.2)]:
            p = c.beginPath()
            p.moveTo(cx, cy + (dy + 2.8) * mm)
            p.lineTo(cx + w * mm, cy + dy * mm)
            p.lineTo(cx - w * mm, cy + dy * mm)
            p.close()
            c.drawPath(p, stroke=1, fill=1)
        c.rect(cx - 1.0 * mm, cy - 5 * mm, 2.0 * mm, 2.5 * mm, stroke=1, fill=1)
        draw_star(c, cx, cy + 4.8 * mm, 1.5 * mm, 0.7 * mm, fill=1)
    elif fid == "earth_day":
        # 地球
        c.circle(cx, cy, 4.8 * mm, stroke=1, fill=1)
        c.ellipse(cx - 2.3 * mm, cy - 4.8 * mm, cx + 2.3 * mm, cy + 4.8 * mm, stroke=1, fill=0)
        c.line(cx - 4.8 * mm, cy, cx + 4.8 * mm, cy)
        c.line(cx - 4.0 * mm, cy + 2.4 * mm, cx + 4.0 * mm, cy + 2.4 * mm)
        c.line(cx - 4.0 * mm, cy - 2.4 * mm, cx + 4.0 * mm, cy - 2.4 * mm)
    elif fid == "book_day":
        # 攤開的書本
        c.rect(cx - 5 * mm, cy - 3.5 * mm, 5 * mm, 7 * mm, stroke=1, fill=1)
        c.rect(cx, cy - 3.5 * mm, 5 * mm, 7 * mm, stroke=1, fill=1)
        c.line(cx - 3.8 * mm, cy + 1.5 * mm, cx - 1.2 * mm, cy + 1.5 * mm)
        c.line(cx - 3.8 * mm, cy - 0.5 * mm, cx - 1.2 * mm, cy - 0.5 * mm)
        c.line(cx + 1.2 * mm, cy + 1.5 * mm, cx + 3.8 * mm, cy + 1.5 * mm)
        c.line(cx + 1.2 * mm, cy - 0.5 * mm, cx + 3.8 * mm, cy - 0.5 * mm)
    elif fid == "labor_day":
        # 齒輪
        c.circle(cx, cy, 3.8 * mm, stroke=1, fill=1)
        for a in range(0, 360, 45):
            rad = math.radians(a)
            c.line(cx + 3.8 * mm * math.cos(rad), cy + 3.8 * mm * math.sin(rad), cx + 5.2 * mm * math.cos(rad), cy + 5.2 * mm * math.sin(rad))
        c.circle(cx, cy, 1.5 * mm, stroke=1, fill=0)
    elif fid == "mother_language_day":
        # 對話泡泡
        c.roundRect(cx - 5 * mm, cy - 2 * mm, 10 * mm, 6.5 * mm, 2 * mm, stroke=1, fill=1)
        c.line(cx - 2 * mm, cy - 2 * mm, cx - 3.5 * mm, cy - 4.5 * mm)
        c.line(cx - 3.5 * mm, cy - 4.5 * mm, cx, cy - 2 * mm)
        c.line(cx - 3 * mm, cy + 2 * mm, cx + 3 * mm, cy + 2 * mm)
        c.line(cx - 3 * mm, cy + 0.2 * mm, cx + 1.5 * mm, cy + 0.2 * mm)
    elif fid == "handwashing_day":
        # 肥皂與泡泡
        c.roundRect(cx - 4.2 * mm, cy - 3.8 * mm, 8.4 * mm, 4.2 * mm, 1.8 * mm, stroke=1, fill=1)
        c.circle(cx - 2.2 * mm, cy + 2.5 * mm, 1.4 * mm, stroke=1, fill=1)
        c.circle(cx + 1.5 * mm, cy + 3.2 * mm, 1.8 * mm, stroke=1, fill=1)
        c.circle(cx + 3.6 * mm, cy + 1.2 * mm, 1.0 * mm, stroke=1, fill=1)
    elif fid == "migrants_day":
        # 兩人並肩笑臉
        for dx in [-2.4, 2.4]:
            c.circle(cx + dx * mm, cy + 2.2 * mm, 1.8 * mm, stroke=1, fill=1)
            c.arc(cx + (dx - 2.2) * mm, cy - 4.5 * mm, cx + (dx + 2.2) * mm, cy - 0.2 * mm, 0, 180)
    elif fid == "no_spanking_day":
        # 笑臉守護
        c.circle(cx, cy, 4.6 * mm, stroke=1, fill=1)
        c.circle(cx - 1.6 * mm, cy + 1.0 * mm, 0.6 * mm, stroke=1, fill=1)
        c.circle(cx + 1.6 * mm, cy + 1.0 * mm, 0.6 * mm, stroke=1, fill=1)
        c.arc(cx - 2.2 * mm, cy - 2.5 * mm, cx + 2.2 * mm, cy + 0.5 * mm, 200, 140)
    elif fid == "czech_childrens_day":
        # 慶典小旗幟
        c.line(cx - 4.5 * mm, cy + 3 * mm, cx + 4.5 * mm, cy + 3 * mm)
        for dx in [-3.0, 0, 3.0]:
            p = c.beginPath()
            p.moveTo(cx + (dx - 1.3) * mm, cy + 3 * mm)
            p.lineTo(cx + (dx + 1.3) * mm, cy + 3 * mm)
            p.lineTo(cx + dx * mm, cy - 0.8 * mm)
            p.close()
            c.drawPath(p, stroke=1, fill=1)
        c.circle(cx, cy - 3.2 * mm, 1.6 * mm, stroke=1, fill=1)
    elif fid == "singapore_childrens_day":
        # 踏青帳篷＋太陽
        p = c.beginPath()
        p.moveTo(cx - 1 * mm, cy + 3 * mm)
        p.lineTo(cx + 4 * mm, cy - 4 * mm)
        p.lineTo(cx - 5 * mm, cy - 4 * mm)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.circle(cx + 3.2 * mm, cy + 3.2 * mm, 1.5 * mm, stroke=1, fill=1)

    c.restoreState()


def draw_header(c, student_label, page_label):
    c.setFont(FONT_BOLD, 10)
    c.setFillColor(colors.black)
    c.drawString(MARGIN_X, PAGE_H - 13 * mm, f"康軒四上社會 4-3《現代的節日》黑白對戰閃卡 ｜ {student_label}")
    c.setFont(FONT_REG, 9)
    c.setFillColor(colors.HexColor("#333333"))
    c.drawRightString(PAGE_W - MARGIN_X, PAGE_H - 13 * mm, page_label)
    c.setFont(FONT_REG, 8)
    c.drawString(MARGIN_X, 9 * mm, "對戰玩法：兩人同時出牌，先搶答「國曆日期＋五大分類」者勝；若都答對，比右下角「★戰力」或「猜拳」決定勝負！")


def draw_card_front(c, x, y, item, idx):
    # 外框剪裁虛線
    c.saveState()
    c.setDash(3, 3)
    c.setStrokeColor(colors.HexColor("#666666"))
    c.setLineWidth(0.8)
    c.rect(x, y, CARD_W, CARD_H)
    c.restoreState()

    pad = 2.5 * mm
    ix, iy, iw, ih = x + pad, y + pad, CARD_W - 2 * pad, CARD_H - 2 * pad
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.setLineWidth(1.2)
    c.roundRect(ix, iy, iw, ih, 3 * mm, stroke=1, fill=1)

    # 頂部黑白區分（基礎：白底黑線；進階：淺灰底黑線）
    bar_h = 6.2 * mm
    if item["deck"] == "進階":
        c.setFillColor(colors.HexColor("#E5E7EB"))
        c.roundRect(ix, iy + ih - bar_h, iw, bar_h, 2.5 * mm, stroke=1, fill=1)
    else:
        c.line(ix, iy + ih - bar_h, ix + iw, iy + ih - bar_h)

    c.setFont(FONT_BOLD, 8)
    c.setFillColor(colors.black)
    c.drawString(ix + 3 * mm, iy + ih - 4.5 * mm, f"#{idx:02d} 【{item['deck']}】")
    c.setFont(FONT_REG, 7.5)
    c.drawRightString(ix + iw - 3 * mm, iy + ih - 4.5 * mm, item["source"])

    # 簡易向量插圖（左側）＋ 節日大字（右側）
    draw_simple_icon(c, item["id"], ix + 13 * mm, iy + ih * 0.56)

    title_size = 15 if len(item["name"]) <= 6 else (12.5 if len(item["name"]) <= 8 else 11)
    c.setFont(FONT_BOLD, title_size)
    c.setFillColor(colors.black)
    c.drawCentredString(ix + iw * 0.62, iy + ih * 0.53, item["name"])

    # 題目提示區（灰框白底）
    c.setFillColor(colors.HexColor("#F3F4F6"))
    c.setStrokeColor(colors.HexColor("#9CA3AF"))
    c.setLineWidth(0.7)
    c.roundRect(ix + 4 * mm, iy + 9.8 * mm, iw - 8 * mm, 6.2 * mm, 1.8 * mm, stroke=1, fill=1)
    c.setFont(FONT_BOLD, 8)
    c.setFillColor(colors.black)
    c.drawCentredString(ix + iw / 2, iy + 11.9 * mm, "搶答：國曆日期 ？  五大分類 ？")

    # 底部純黑白對戰數值
    stars = "★" * item["power"] + "☆" * (3 - item["power"])
    c.setFont(FONT_BOLD, 9)
    c.setFillColor(colors.black)
    c.drawString(ix + 3.5 * mm, iy + 3.0 * mm, f"戰力 {stars}")

    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.setLineWidth(1)
    c.roundRect(ix + iw - 21 * mm, iy + 2.0 * mm, 17.5 * mm, 5.4 * mm, 2 * mm, stroke=1, fill=1)
    c.setFont(FONT_BOLD, 8)
    c.setFillColor(colors.black)
    c.drawCentredString(ix + iw - 12.25 * mm, iy + 3.6 * mm, f"拳：{item['rps']}")


def draw_card_back(c, x, y, item, idx):
    c.saveState()
    c.setDash(3, 3)
    c.setStrokeColor(colors.HexColor("#666666"))
    c.setLineWidth(0.8)
    c.rect(x, y, CARD_W, CARD_H)
    c.restoreState()

    pad = 2.5 * mm
    ix, iy, iw, ih = x + pad, y + pad, CARD_W - 2 * pad, CARD_H - 2 * pad
    cat = CATEGORIES[item["cat"]]

    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.setLineWidth(1.2)
    c.roundRect(ix, iy, iw, ih, 3 * mm, stroke=1, fill=1)

    bar_h = 6.2 * mm
    c.setFillColor(colors.HexColor("#E5E7EB"))
    c.roundRect(ix, iy + ih - bar_h, iw, bar_h, 2.5 * mm, stroke=1, fill=1)
    c.setFont(FONT_BOLD, 8.2)
    c.setFillColor(colors.black)
    c.drawString(ix + 3 * mm, iy + ih - 4.5 * mm, f"分類：{cat['name']}")
    c.setFont(FONT_REG, 7.5)
    c.drawRightString(ix + iw - 3 * mm, iy + ih - 4.5 * mm, f"#{idx:02d}")

    c.setFont(FONT_BOLD, 10)
    c.drawString(ix + 3.2 * mm, iy + ih - 12.2 * mm, item["name"])
    c.setFont(FONT_BOLD, 9.5)
    c.drawRightString(ix + iw - 3.2 * mm, iy + ih - 12.2 * mm, item["date"])

    c.setFont(FONT_REG, 7.6)
    lines = wrap_text(c, item["meaning"], FONT_REG, 7.6, iw - 6.5 * mm)
    ty = iy + ih - 17.8 * mm
    for line in lines[:3]:
        c.drawString(ix + 3.2 * mm, ty, line)
        ty -= 3.8 * mm

    c.setFillColor(colors.HexColor("#F3F4F6"))
    c.setStrokeColor(colors.HexColor("#9CA3AF"))
    c.setLineWidth(0.7)
    c.roundRect(ix + 2.5 * mm, iy + 2.0 * mm, iw - 5 * mm, 5.6 * mm, 1.5 * mm, stroke=1, fill=1)
    c.setFont(FONT_BOLD, 7.5)
    c.setFillColor(colors.black)
    c.drawCentredString(ix + iw / 2, iy + 3.8 * mm, f"小撇步：{item['tip']}")


def render_one_set(c, student_label):
    for half_idx in range(2):
        batch = FESTIVALS[half_idx * 10 : (half_idx + 1) * 10]
        base_num = half_idx * 10 + 1

        draw_header(c, student_label, f"第 {half_idx * 2 + 1}/4 頁（正面・黑白長邊雙面列印）")
        for i, item in enumerate(batch):
            col = i % COLS
            row = i // COLS
            x = MARGIN_X + col * CARD_W
            y = TOP_Y - (row + 1) * CARD_H
            draw_card_front(c, x, y, item, base_num + i)
        c.showPage()

        draw_header(c, student_label, f"第 {half_idx * 2 + 2}/4 頁（背面・黑白長邊雙面列印）")
        for i, item in enumerate(batch):
            col = 1 - (i % COLS)
            row = i // COLS
            x = MARGIN_X + col * CARD_W
            y = TOP_Y - (row + 1) * CARD_H
            draw_card_back(c, x, y, item, base_num + i)
        c.showPage()


def main():
    out_dir = r"g:\我的雲端硬碟\115四上期中社會複習遊戲\print_cards"
    os.makedirs(out_dir, exist_ok=True)

    single_path = os.path.join(out_dir, "4-3現代的節日_對戰閃卡_黑白插圖版_單份母版(4頁).pdf")
    c1 = canvas.Canvas(single_path, pagesize=A4)
    render_one_set(c1, "通用母版（可影印 28 份）")
    c1.save()

    full_path = os.path.join(out_dir, "4-3現代的節日_對戰閃卡_黑白插圖版_28份全套(112頁).pdf")
    c2 = canvas.Canvas(full_path, pagesize=A4)
    for s in range(1, 29):
        render_one_set(c2, f"第 {s:02d} 號學生")
    c2.save()

    print("Generated:", single_path)
    print("Generated:", full_path)


if __name__ == "__main__":
    main()

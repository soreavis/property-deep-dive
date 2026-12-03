#!/usr/bin/env python3
"""Unit tests for scripts/provenance.py. Run: python3 scripts/provenance-test.py"""

from __future__ import annotations

import importlib.util
import re
import sys
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location("provenance", Path(__file__).parent / "provenance.py")
P = sys.modules["provenance"] = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

PAD = " Lorem ipsum dolor sit amet." * 10


def page(text):
    return P.EL.SV.FetchResult("https://x", "OK", text=text + PAD)


def patch(new, old="- old line", url="https://x", **evidence):
    return {"old": old, "new": new, "evidence": [{"url": url, "fact": "f", **evidence}]}


class Numbers(unittest.TestCase):
    def test_a_printed_number_keeps_both_readings(self):
        self.assertEqual(P.readings("12.951"), [12.951, 12951.0])
        self.assertEqual(P.readings("3,067.75"), [3067.75, 306775.0])

    def test_rounding_interval_is_half_a_unit_of_the_last_digit(self):
        self.assertEqual(P.rounding_interval("85", 1000), [(84500.0, 85500.0)])


class Gate(unittest.TestCase):
    def audit(self, new, text, **kw):
        return P.audit_patch(patch(new, **kw), {"https://x": page(text)})

    def test_a_rounded_figure_is_grounded_by_the_exact_one(self):
        self.assertEqual(self.audit("- Price €85k", "Cena 85.200 eura")["status"], "CLEAN")

    def test_a_transposed_figure_is_a_near_miss_naming_the_real_one(self):
        f = self.audit("- Price €12,591/m²", "Prix moyen 12 951 euros")["findings"][0]
        self.assertEqual((f["kind"], f["page_has"]), ("near miss", ["12951"]))

    def test_one_wrong_digit_is_a_near_miss(self):
        self.assertEqual(self.audit("- Fee €3,467", "Tarif 3,067 euros")["findings"][0]["kind"], "near miss")

    def test_an_invented_figure_is_ungrounded(self):
        self.assertEqual(self.audit("- Tax 7.7%", "Stopa 2,5 %")["findings"][0]["kind"], "ungrounded")

    def test_a_figure_already_in_the_old_line_is_not_new(self):
        self.assertEqual(self.audit("- Tax 7.7% (2026 data)", "x", old="- Tax 7.7%")["status"], "CLEAN")

    def test_a_computed_figure_must_be_derivable_from_its_line(self):
        ok = "- RSD 10,000,000 at 117.37 is ~€85,200 (computed)"
        self.assertEqual(self.audit(ok, "kurs dinara")["findings"], [])
        self.assertEqual(self.audit("- RSD 10 at 2 is ~€85,200 (computed)", "kurs")["findings"][0]["kind"], "underived")

    def test_a_missing_figure_is_not_flagged_while_a_page_went_unread(self):
        item = {"old": "", "new": "- Tax 7.7%", "evidence": [{"url": "https://x"}, {"url": "https://y"}]}
        self.assertEqual(P.audit_patch(item, {"https://x": page("Stopa 2,5 %")})["findings"], [])

    def test_no_readable_page_is_unverifiable(self):
        self.assertEqual(P.audit_patch(patch("- Tax 7.7%"), {})["status"], "UNVERIFIABLE")

    def test_a_quote_must_stand_on_the_page(self):
        text = "Porez na prenos apsolutnih prava iznosi dva i po procenta od kupoprodajne cene nepokretnosti"
        self.assertEqual(self.audit("- none", text, quote="apsolutnih prava iznosi dva i po procenta")["findings"], [])
        bad = self.audit("- none", text, quote="Porez je ukinut za sve kupce prve nekretnine od januara ove godine")
        self.assertEqual(bad["findings"][0]["kind"], "quote not on page")


class Quotes(unittest.TestCase):
    # From the TREIF PDF whose quote held the TW earthquake-insurance patch of the 2026-12-01 refresh.
    TW = "保險   採全國單一費率\n      保額新台幣150萬元，每年保費新台幣1,350元\n費率    保額低於新台幣150萬元者，按比例計算。"
    SR = "Porez na prenos apsolutnih prava iznosi dva i po procenta od kupoprodajne cene. Stopa 2,5 %."
    KR = "재산세\n\n 과세기준일 : 매년 6월 1일\n\n 납세의무자"
    MLIT = "約576万件（令和８年3月31日時点）の取引価格情\n報を提供しています"
    EN = ("2,348 new homes were sold in the third quarter of 2026, up 4.2 % on the second quarter and 11.5 % "
          "on a year earlier, the statistics bureau said on 14 November 2026")
    # Two sentences per script, a non-resident and a resident rate that share most words: the quote, a word
    # of it and another word, its negation and the plain form, and a splice of the first sentence's start
    # with the second sentence's figure.
    SCRIPTS = (
        ("Buyers who are not residents pay a transfer tax of 6 % of the price. Buyers who are residents pay a transfer tax of 2 % of the assessed value.",
         "Buyers who are not residents pay a transfer tax of 6 % of the price", "transfer", "stamp", "are not", "are",
         "Buyers who are not residents pay a transfer tax of 2 % of the assessed value"),
        ("Купци који нису резиденти плаћају порез на пренос од 6 % цене. Купци који су резиденти плаћају порез на пренос од 2 % процењене вредности.",
         "Купци који нису резиденти плаћају порез на пренос од 6 % цене", "порез", "таксу", "нису", "су",
         "Купци који нису резиденти плаћају порез на пренос од 2 % процењене вредности"),
        ("Οι αγοραστές που δεν είναι κάτοικοι πληρώνουν φόρο μεταβίβασης 6 % επί της τιμής. "
         "Οι αγοραστές που είναι κάτοικοι πληρώνουν φόρο μεταβίβασης 2 % επί της αντικειμενικής αξίας.",
         "Οι αγοραστές που δεν είναι κάτοικοι πληρώνουν φόρο μεταβίβασης 6 % επί της τιμής", "φόρο", "τέλος", "δεν είναι", "είναι",
         "Οι αγοραστές που δεν είναι κάτοικοι πληρώνουν φόρο μεταβίβασης 2 % επί της αντικειμενικής αξίας"),
        ("קונים שאינם תושבי ישראל משלמים מס רכישה של 8% מהמחיר. קונים שהם תושבי ישראל משלמים מס רכישה של 3.5% משווי הדירה.",
         "קונים שאינם תושבי ישראל משלמים מס רכישה של 8% מהמחיר", "רכישה", "שבח", "שאינם", "שהם",
         "קונים שאינם תושבי ישראל משלמים מס רכישה של 3.5% משווי הדירה"),
        ("يدفع المشترون غير المقيمين رسوم تسجيل بنسبة 4% من السعر. يدفع المشترون المقيمون رسوم تسجيل بنسبة 2% من القيمة المقدرة.",
         "يدفع المشترون غير المقيمين رسوم تسجيل بنسبة 4% من السعر", "تسجيل", "نقل", "غير المقيمين", "المقيمين",
         "يدفع المشترون غير المقيمين رسوم تسجيل بنسبة 2% من القيمة المقدرة"),
        ("ผู้ซื้อที่ไม่ใช่ผู้มีถิ่นที่อยู่ในประเทศ ต้องเสียภาษี 6% ของราคาขาย ผู้ซื้อที่เป็นผู้มีถิ่นที่อยู่ในประเทศ ต้องเสียภาษี 2% ของราคาประเมิน",
         "ผู้ซื้อที่ไม่ใช่ผู้มีถิ่นที่อยู่ในประเทศ ต้องเสียภาษี 6% ของราคาขาย", "ภาษี", "ค่าธรรมเนียม", "ไม่ใช่", "เป็น",
         "ผู้ซื้อที่ไม่ใช่ผู้มีถิ่นที่อยู่ในประเทศ ต้องเสียภาษี 2% ของราคาประเมิน"),
        ("居住者でない買主は売買価格の6%を納付する。居住者である買主は売買価格の2%を納付しない。",
         "居住者でない買主は売買価格の6%を納付する", "納付", "還付", "でない", "である", "居住者でない買主は売買価格の2%を納付しない"),
        ("本地居民購買第二套住宅不須繳納6%印花稅。外地居民購買第二套住宅須繳納2%印花稅及登記費。",
         "本地居民購買第二套住宅不須繳納6%印花稅", "印花稅", "契稅", "不須", "須", "本地居民購買第二套住宅須繳納2%印花稅及登記費"),
        ("국내에 거주하지 않는 매수인은 취득세를 매매가의 6% 납부합니다. 국내에 거주하는 매수인은 취득세를 매매가의 2% 납부하고 등록세는 면제됩니다.",
         "국내에 거주하지 않는 매수인은 취득세를 매매가의 6% 납부합니다", "취득세를", "등록세를", "거주하지 않는", "거주하는",
         "국내에 거주하지 않는 매수인은 취득세를 매매가의 2% 납부하고 등록세는 면제됩니다"),
    )

    def held(self, quote, text):
        return bool(P.audit_patch(patch("- none", quote=quote), {"https://x": page(text)})["findings"])

    def each_script(self, change):
        for text, quote, *rest in self.SCRIPTS:
            self.assertFalse(self.held(quote, text), quote)
            self.assertTrue(self.held(change(quote, *rest), text), change(quote, *rest))

    def test_a_changed_digit_is_held_in_every_script(self):
        self.each_script(lambda q, *_: re.sub(r"\d", lambda m: str(int(m[0]) + 1), q, count=1))

    def test_a_changed_word_is_held_in_every_script(self):
        self.each_script(lambda q, word, other, *_: q.replace(word, other))

    def test_a_dropped_negation_is_held_in_every_script(self):
        self.each_script(lambda q, word, other, negated, plain, _: q.replace(negated, plain, 1))

    def test_a_splice_of_two_sentences_is_held_in_every_script(self):
        self.each_script(lambda q, *rest: rest[-1])

    def test_a_short_quote_passes_only_as_printed(self):
        for quote, changed, text in (("iznosi", "iznosu", self.SR), ("iznosi dva", "iznosi tri", self.SR),
                                     ("iznosi dva i", "iznosi dva a", self.SR), ("iznosi dva i po", "iznosi dva i pol", self.SR),
                                     ("과세기준일", "과세표준일", self.KR), ("매년 6월", "매년 7월", self.KR),
                                     ("保額", "保證", self.TW), ("新台幣150萬", "新台幣160萬", self.TW)):
            self.assertFalse(self.held(quote, text), quote)
            self.assertTrue(self.held(changed, text), changed)

    def test_a_quote_cut_inside_a_word_or_elided_is_held(self):
        # "0.5 percent" cut from "0.5 percentage points" changes the claim, so words are compared whole.
        text = "Rates on existing home loans are expected to fall by around 0.5 percentage points on average"
        self.assertFalse(self.held("expected to fall by around 0.5 percentage points", text))
        self.assertTrue(self.held("expected to fall by around 0.5 percent", text))
        self.assertTrue(self.held("xpected to fall by around 0.5", text))
        self.assertTrue(self.held("Porez na prenos ... iznosi dva i po procenta", self.SR))
        self.assertTrue(self.held("Porez naprenos apsolutnih prava", self.SR))
        self.assertTrue(self.held("…", self.SR))  # nothing left to check is held

    def test_case_line_breaks_and_punctuation_do_not_matter(self):
        self.assertFalse(self.held("Iznosi Dva i po", self.SR))
        self.assertFalse(self.held("third quarter of 2026 up 4.2 %", self.EN.replace(" of 2026,", " of\n2026 ,")))
        self.assertFalse(self.held("Total | 7.7% | 18% of wages", "Total 7.7% 18% of wages"))  # agents quote table rows with |
        for p in ".,/~-":  # punctuation after a number is no part of it
            self.assertFalse(self.held("third quarter of 2026", self.EN.replace(" of 2026,", f" of 2026{p}")), p)
            self.assertFalse(self.held(f"third quarter of 2026{p}", self.EN.replace(" of 2026, ", f" of 2026{p}\n")), p)

    def test_a_quote_stopping_at_an_accent_is_held(self):
        # NFC keeps foncière one word; decomposed, its accent would split it and "foncie" would pass.
        self.assertTrue(self.held("la taxe foncie", "la taxe foncière est de 5 %"))
        self.assertFalse(self.held("la taxe foncie\u0300re", "la taxe foncière est de 5 %"))  # a decomposed quote matches

    def test_a_ligature_on_the_page_matches(self):
        # PDF text layers print ﬁ and ﬂ; casefold, unlike lower, reads them as fi and fl.
        self.assertFalse(self.held("la stabilité financière des communes", "la stabilité ﬁnancière des communes"))

    def test_a_chinese_quote_on_the_page_passes(self):
        self.assertFalse(self.held("保額新台幣150萬元，每年保費新台幣1,350元", self.TW))
        self.assertFalse(self.held("新台幣150萬元", self.TW))  # starts inside a run of characters
        self.assertFalse(self.held("保額新台幣150萬元，每年保費新台幣1,350元", "保額新台幣150萬\n元，每年保 費新台幣1,350元"))
        self.assertFalse(self.held("㩒制度", "㗎㩒制度"))  # Extension A characters are Han too
        self.assertFalse(self.held("\ufa11町の固定資産税", "山\ufa11\ufa11町の固定資産税"))  # so are the unified ideographs of the compatibility block

    def test_an_invented_chinese_quote_is_held(self):
        self.assertTrue(self.held("保額新台幣300萬元，每年保費新台幣1,350元", self.TW))
        self.assertTrue(self.held("新台幣300萬元", self.TW))
        tax = "（三）持有房屋、土地之期間超過五年者，稅率為百分之二十。"
        self.assertTrue(self.held("持有房屋、土地之期間超過五年者，稅率為百分之三十", tax))  # a Han numeral, no digit
        self.assertTrue(self.held("未過五年者，稅率為百分之二十", tax))  # the first character changed

    def test_a_splice_over_a_shared_run_is_held(self):
        # From a cached TW page: two passages share 經濟損失, so each half of the splice is on the page.
        tw = "疏散超過200萬人，估計經濟損失達380億美元【註7】。災害造成的經濟損失約2210億美元，其中風暴佔了72%"
        self.assertFalse(self.held("疏散超過200萬人，估計經濟損失達380億美元", tw))
        self.assertTrue(self.held("疏散超過200萬人，估計經濟損失約2210億美元", tw))
        jp = "住宅用地の固定資産税の税率は1.4%です。商業用地の固定資産税の税率は2.1%です。"
        self.assertTrue(self.held("住宅用地の固定資産税の税率は2.1%です", jp))
        mixed = "Tokyo (東京) residential land tax rate is 1.4 %. Osaka (大阪) land tax rate is 2.1 % for non-residential land."
        self.assertFalse(self.held("Osaka (大阪) land tax rate is 2.1 % for non-residential land", mixed))
        self.assertTrue(self.held("Tokyo (東京) residential land tax rate is 2.1 %", mixed))
        self.assertTrue(self.held("Osaka (大阪) land tax rate is 2.1 % for non-resident", mixed))

    def test_a_japanese_quote_on_the_page_passes(self):
        # The page breaks the line inside 情報.
        self.assertFalse(self.held("約576万件（令和８年3月31日時点）の取引価格情報を提供しています", self.MLIT))
        self.assertFalse(self.held("取引価格情報を提供してい", self.MLIT))  # ends inside a run of kana
        self.assertFalse(self.held("ンション（区分所有）季節調整値", "R8.4 マンション（区分所有）季節調整値 233.8"))  # starts inside katakana
        for dot in "・゠":  # kana, not punctuation: a 不 (not) dropped after one is held
            self.assertTrue(self.held(f"{dot}動産・建設業", f"建設業{dot}不動産・建設業"), dot)
        self.assertFalse(self.held("成長率は2.1%", "実質GDP成長率は2.1%となった"))  # starts after Latin letters

    def test_a_compatibility_ideograph_on_the_page_matches(self):
        self.assertFalse(self.held("這一部份都由政府免費施工", "這一部份\ufa26由政府免費施工"))

    def test_a_thai_lao_burmese_or_khmer_quote_may_start_and_end_at_any_word(self):
        th = "ผู้ขายต้องเสียภาษีธุรกิจเฉพาะในอัตราร้อยละ 3.3 ของรายรับก่อนหักรายจ่ายใดๆ"
        lo = "ຜູ້ຊື້ຕ້ອງເສຍຄ່າທຳນຽມການໂອນສິດນຳໃຊ້ທີ່ດິນໃນອັດຕາ 1% ຂອງມູນຄ່າທີ່ດິນ"
        my = "ရောင်းချသူသည်ဝင်ငွေခွန် 10% ကိုပေးဆောင်ရမည်။ တံဆိပ်ခေါင်းခွန် 2% ကိုဝယ်ယူသူကပေးဆောင်ရသည်"
        km = "ពន្ធលើការផ្ទេរកម្មសិទ្ធិអចលនវត្ថុ គឺ ៤% នៃតម្លៃអចលនវត្ថុ ដែលត្រូវបង់ដោយអ្នកទិញ។ ពន្ធប្រថាប់ត្រា"
        for quote, text in (("ภาษีธุรกิจเฉพาะในอัตราร้อยละ 3.3 ของรายรับ", th), ("ການໂອນສິດນຳໃຊ້ທີ່ດິນ", lo),
                            ("တံဆိပ်ခေါင်းခွန် 2% ကိုဝယ်ယူသူက", my), ("ផ្ទេរកម្មសិទ្ធិអចលនវត្ថុ គឺ ៤% នៃតម្លៃ", km),
                            ("ပေးဆောင်ရမည် တံဆိပ်ခေါင်း", my), ("ដោយអ្នកទិញ ពន្ធ", km)):  # the last two drop a full stop
            self.assertFalse(self.held(quote, text), quote)
        self.assertTrue(self.held("ภาษีธุรกิจเฉพาะในอัตราร้อยละ 3.5 ของรายรับ", th))
        self.assertTrue(self.held("ภาษีธุรกิจในอัตราร้อยละ 3.3 ของรายรับ", th))  # เฉพาะ (specific) dropped
        for p in "၌၍၎၏":  # particles (at, and, it, of), not punctuation: a dropped one is held
            self.assertTrue(self.held("ရန်ကုန်မြို့ နေထိုင်သော", f"ရန်ကုန်မြို့{p} နေထိုင်သော နိုင်ငံခြားသားများ"), p)
        self.assertTrue(self.held("ရန်ကုန်မြို့၏ နေထိုင်သော", "ရန်ကုန်မြို့၌ နေထိုင်သော နိုင်ငံခြားသားများ"))  # ၏ (of) for ၌ (at)

    def test_a_changed_digit_is_held_wherever_it_sits(self):
        self.assertFalse(self.held(self.EN, self.EN))
        kr = "６월 １일 현재 토지, 건축물, 주택을 소유한 자는 재산세를 납부해야 합니다"  # full-width digits
        for quote, text in (("約676万件（令和８年3月31日時点）の取引価格情報を提供しています", self.MLIT),
                            ("約576万件（令和８年3月30日時点）の取引価格情報を提供しています", self.MLIT),
                            ("保額新台幣150萬元，每年保費新台幣1,550元", self.TW),
                            (self.EN.replace("2,348", "3,348"), self.EN),
                            (self.EN.replace("4.2", "5.2"), self.EN),
                            (self.EN.replace("November 2026", "November 2027"), self.EN),
                            (kr.replace("６월", "７월"), kr)):
            self.assertTrue(self.held(quote, text), quote)

    def test_a_number_keeps_its_sign_and_inner_punctuation(self):
        jp = "前年比▲0.5%で、商業地の上昇率は1～5%の範囲で推移した。"
        en = "Prices fell -0.5 % in the quarter, and fees of 1,500 euros cover 1/2 of the deposit under Articles L211-11 to L211-16."
        for quote, text in (("前年比0.5%で、商業地の", jp), ("商業地の上昇率は1.5%の範囲", jp), ("Prices fell 0.5 % in the quarter", en),
                            ("fees of 1.500 euros cover", en), ("euros cover 1.2 of the deposit", en), ("Articles L211-11 to L211.16", en),
                            ("fees of 1,234.567 euros cover", "fees of 1,234,567 euros cover the deposit")):
            self.assertTrue(self.held(quote, text), quote)
        for sep in ".,/~-":  # a number written another way is held
            self.assertTrue(self.held("cena 1 500 eura", f"cena 1{sep}500 eura"), sep)
        for dash in "\u2212\u2013\u2014\uff0d\u2010\u2011\u25b2\u25b3":  # minus forms PDFs print, ▲△ the Japanese minus
            self.assertTrue(self.held("0.5 % in the quarter", f"Prices fell {dash}0.5 % in the quarter"), dash)
        self.assertTrue(self.held("~500 eura", "cena 1~500 eura"))  # starts inside a range
        self.assertTrue(self.held("500 euros cover", "fees of 1500 euros cover"))  # starts inside a number
        self.assertTrue(self.held("50 euros cover", "fees of 1,350 euros cover"))
        for sign in "\u2212\u25b2\u25b3":  # tables print the sign apart from its number: 全 国 ▲ 0.4
            for quote in (f"全国 {sign} 0.4 0.3", f"全国 {sign}0.4 0.3"):
                self.assertFalse(self.held(quote, f"全 国 {sign} 0.4 0.3 1.0"), quote)
            self.assertTrue(self.held("全国 0.4 0.3", f"全 国 {sign} 0.4 0.3 1.0"), sign)
        self.assertTrue(self.held("全国 0.4 0.3", "全 国 ▲\u30000.4 0.3 1.0"))  # an ideographic space joins too
        self.assertTrue(self.held("全国 0.4 0.3", "全 国 ▲\t\u2009   0.4 0.3 1.0"))  # so does a run of tabs and other spaces
        for dash in "\u2013\uff0d":  # a spaced dash or hyphen-minus is no sign
            self.assertFalse(self.held("€85,000.00 - 5% from", f"to €85,000.00 {dash} 5% from €85,000.01"), dash)
        self.assertFalse(self.held("2024 1.5 0.3", "2023 1.2 \u2212\n2024 1.5 0.3"))  # a nil cell ends the row above
        for quote, text in (("前年比-0.5%で、商業地の", jp), ("Prices fell −0.5 % in the quarter", en),
                            ("1.2 % in the quarter", "Prices rose +1.2 % in the quarter"),  # + is a symbol, not a sign
                            ("Lei n.º 82/2023, de 29/12", "Lei n.º 82/2023, de 29\u200b/12\u200b)"),
                            ("מחויבת ב-50.33 ₪ למ״ר לשנה", "מחויבת ב50.33 ₪ למ״ר לשנה")):  # a hyphen after a letter is no minus
            self.assertFalse(self.held(quote, text), quote)

    def test_a_changed_symbol_is_held(self):
        for quote, text in (("tax of 5 ‰ on the price", "tax of 5 % on the price"), ("tax of 5 on the price", "tax of 5 % on the price"),
                            ("tax of 5 on the price", "tax of 5 ‰ on the price"), ("costs 40 $ per m²", "costs 40 € per m²"),
                            ("for an area < 120 m²", "for an area > 120 m²"), ("전용면적 85㎥ 이하", "전용면적 85㎡ 이하"),
                            ("गाँव का मैला", "गाँव का मेला"),  # मेला (fair) and मैला (dirty) differ in a non-spacing vowel sign
                            ("床面積＜50㎡の住宅", "床面積＞50㎡の住宅"),  # full-width < and >
                            ("fell 0.5 % in the quarter", "Prices fell ˗0.5 % in the quarter")):  # ˗ is a modifier minus
            self.assertTrue(self.held(quote, text), quote)

    def test_a_changed_spacing_vowel_sign_is_held(self):
        # दिन (day) and दीन (poor) differ only in a spacing vowel sign (category Mc), as many Devanagari and Khmer words do.
        self.assertFalse(self.held("तीस दिन के भीतर", "कर तीस दिन के भीतर देना होगा"))
        self.assertTrue(self.held("तीस दीन के भीतर", "कर तीस दिन के भीतर देना होगा"))

    def test_other_forms_of_percent_signs_and_arabic_separators_read_as_plain_ones(self):
        zh = "对个人出租住房取得的所得减按10％的税率征收个人所得税"
        self.assertFalse(self.held("所得减按10%的税率征收", zh))
        self.assertTrue(self.held("所得减按10的税率征收", zh))  # a dropped ％ is held like a dropped %
        for sign, plain in zip("﹪٪؉؊", "%%‰‱"):
            self.assertFalse(self.held(f"a levy of 5{plain} on", f"a levy of 5{sign} on the price"), sign)
            self.assertTrue(self.held("a levy of 5 on", f"a levy of 5{sign} on the price"), sign)
        ar = "تبلغ الرسوم ٢٫٥٪ من القيمة أو ١٬٥٠٠ درهم"
        self.assertTrue(self.held("تبلغ الرسوم ٢٬٥٪ من القيمة", ar))  # a thousands separator for the decimal one
        self.assertTrue(self.held("٥٪ من القيمة", ar))  # starts inside a number
        self.assertTrue(self.held("٥٠٠ درهم", ar))
        self.assertFalse(self.held("تبلغ الرسوم ٢.٥٪ من القيمة", ar))  # an ASCII point for the Arabic one

    def test_a_changed_last_word_is_held(self):
        self.assertTrue(self.held("iznosi dva i po procenta od kupoprodajne kuće", self.SR))

    def test_text_repeated_from_the_page_does_not_dilute_a_change(self):
        menu = "Porez na imovinu Porez na prenos Porez na imovinu Porez na prenos Porez na imovinu Porez na prenos"
        text = menu + ". Porez na prenos apsolutnih prava iznosi dva i po procenta."
        self.assertTrue(self.held(menu + " apsolutnih prava iznosi tri procenta", text))

    def test_letters_and_digits_written_together_match_apart(self):
        self.assertFalse(self.held("VAT on a sale of property to a foreign person 294", "VAT on a sale of property to a foreign person294"))

    def test_korean_is_compared_by_word(self):
        self.assertFalse(self.held("과세기준일 : 매년 6월 1일", self.KR))
        self.assertTrue(self.held("과세기준일 : 매년 7월 1일", self.KR))
        self.assertTrue(self.held("기준일 : 매년 6월 1일", self.KR))  # starts inside 과세기준일

    def test_a_word_inserted_in_a_korean_quote_is_held(self):
        # One word inserted into a long verbatim Korean quote whose numbers split from their counters.
        kr = "산출세액의 2분의1은 매년 7월16일부터 7월31일까지, 나머지 2분의1은 9월16일부터 9월30일까지 주택분 재산세로 부과합니다."
        self.assertFalse(self.held(kr, kr))
        self.assertTrue(self.held(kr.replace("나머지", "나머지 다음"), kr))

    def test_full_width_digits_and_number_punctuation_are_not_folded(self):
        jp = "税率 1,000万円以下 10%"
        self.assertFalse(self.held("1,000万円以下 10%", jp))
        self.assertTrue(self.held("１,０００万円以下 10%", jp))
        self.assertTrue(self.held("1，000万円以下 10%", jp))


if __name__ == "__main__":
    unittest.main()

# -*- coding: utf-8 -*-
"""Sayfa, sozcuk, sekil, tablo ve kaynak olcumu (EN/TR). Salt okur. Kosu (konteyner, PyMuPDF): docker exec -w /workspace adeb_eval python -B raporlar/hakem_2026-12-25/metin_olcum.py
Sozcuk: yorumlar atilir; sekil ve tablo ortamlari duzyazidan ayrilir, altyazilar ayri sayilir; matematik $...$ tek sozcuktur."""
import json, re
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
DIL = {"en": ("paper/manuscript", ["01_introduction", "02_related_work", "03_methodology", "04_experiments", "04z_computational",
                                   "05_discussion", "06_conclusion", "07_appendix"]),
       "tr": ("paper/manuscript_tr", ["01_giris", "02_ilgili_calismalar", "03_yontem", "04_deneyler", "04z_hesaplama", "05_tartisma",
                                      "06_sonuc", "07_ek"])}


def yorumsuz(t):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", s) for s in t.split("\n"))


def grup(t, i):
    d = 0
    for j in range(i, len(t)):
        if t[j] == "{" and t[j - 1] != "\\":
            d += 1
        elif t[j] == "}" and t[j - 1] != "\\":
            d -= 1
            if d == 0:
                return t[i + 1:j]
    return ""


def say(t):
    t = re.sub(r"\\begin\{(equation|align|gather)\*?\}.*?\\end\{\1\*?\}", " M ", t, flags=re.S)
    t = re.sub(r"\$[^$]*\$", " M ", t)
    t = re.sub(r"\\(cite|label|ref|eqref|url|input)\{[^}]*\}", " ", t)
    t = re.sub(r"\\[a-zA-Z@]+\*?", " ", t)
    return len(re.findall(r"[^\W_][\w'’.,%-]*", t))


def olc(dil):
    d, bol = DIL[dil]
    out = {"bolum": {}}
    kaynak = set()
    sek = tab = 0
    for b in bol + ["main"]:
        f = KOK / d / ("main.tex" if b == "main" else f"sections/{b}.tex")
        t = yorumsuz(f.read_text(encoding="utf-8"))
        for m in re.finditer(r"\\cite\{([^}]*)\}", t):
            kaynak |= {x.strip() for x in m.group(1).split(",")}
        if b == "main":
            m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", t, re.S)
            out["ozet_sozcuk"] = say(m.group(1))
            continue
        alt = sum(say(grup(t, m.end() - 1)) for m in re.finditer(r"\\caption\{", t))
        s_, t_ = len(re.findall(r"\\begin\{figure\*?\}", t)), len(re.findall(r"\\begin\{table\*?\}", t))
        sek, tab = sek + s_, tab + t_
        duz = re.sub(r"\\begin\{(figure|table)(\*?)\}.*?\\end\{\1\2\}", " ", t, flags=re.S)
        out["bolum"][b] = {"duzyazi": say(duz), "altyazi": alt, "sekil": s_, "tablo": t_}
    out["duzyazi_toplam"] = sum(v["duzyazi"] for v in out["bolum"].values())
    out["altyazi_toplam"] = sum(v["altyazi"] for v in out["bolum"].values())
    out["sekil"], out["tablo"], out["atif_yapilan_kaynak"] = sek, tab, len(kaynak)
    pdf = KOK / d / "main.pdf"
    import fitz
    say_ = [s.get_text() for s in fitz.open(pdf)]
    n = len(say_)
    son = max(int(x) for s in say_ for x in re.findall(r"^\s*\[(\d+)\]", s, re.M))
    out["sayfa"] = n
    out["kaynakca_son_sayfa"] = max(i + 1 for i, s in enumerate(say_) if re.search(rf"^\s*\[{son}\]", s, re.M))
    out["kaynakca_kayit"] = son
    out["ek_baslangic"] = next((i + 1 for i, s in enumerate(say_) if re.search(r"APPENDIX A\b|APPENDIX\s*$|EK A\b", s, re.M)), None)
    out["sonuc_sayfasi"] = next((i + 1 for i, s in enumerate(say_) if re.search(r"^\s*(VI+\.\s*)?(CONCLUSION|SONUÇ)\s*$", s, re.M)), None)
    return out


o = {k: olc(k) for k in DIL}
bib = (KOK / "paper/manuscript/references.bib").read_text(encoding="utf-8")
o["bib_girdi"] = len(re.findall(r"^@\w+\{", bib, re.M))
print(json.dumps(o, ensure_ascii=False, indent=1))

#!/usr/bin/env python
"""Write palettes/adeb_v3.yaml from OKLCH targets and measure it (contrast, CVD, greyscale).

    python -X utf8 paper/figures_v3/_palet_v3.py

Rule: the two model families are neighbouring hues (teal, sage); everything that is not a model
(robust panel, terms of the split, protocols, settings) is grey. The second channel is the marker
shape (family) and the filled or open mark (initialization, and only that).
"""
import _v3
from _v3 import yaz, SKILL
import sys
import itertools
import json

sys.path.insert(0, str(SKILL / "scripts"))
import oklch_olc as O  # noqa: E402
from motor.figspec import cvd  # noqa: E402

# key: (L, C, h, marker, ls, coded entity)
VARLIK = {
    "vit": (0.47, 0.075, 195, "^", "-", "ViT-Tiny and other vision transformers under study"),
    "r224": (0.67, 0.115, 122, "o", "-", "ResNet-18, 224-pixel pipeline"),
    "r32": (0.59, 0.085, 152, "D", "--", "ResNet-18 with the CIFAR stem (R32)"),
    "panel": (0.775, 0.0, 0, "s", ":", "robust CNN panel member"),
    "xcit": (0.87, 0.0, 0, "v", "-.", "secondary panel member"),
    "sym": (0.36, 0.0, 0, "h", "-", "symmetric similarity (sigma, log tau-bar)"),
    "dir": (0.56, 0.0, 0, "X", "--", "directional part (rho, r)"),
    "vul": (0.69, 0.0, 0, "P", "-.", "vulnerability (omega, log w)"),
    "vurgu": (0.60, 0.105, 48, "*", "-", "one warm accent: numbered links, the key number, a registered limit or a warning"),
    "prot_raw": (0.83, 0.055, 345, "s", "-", "Unconditioned protocol"),
    "prot_tc": (0.685, 0.075, 345, "s", "-", "Target-correct protocol"),
    "prot_bc": (0.525, 0.080, 345, "s", "-", "Both-correct protocol"),
    "prot_ss": (0.36, 0.065, 345, "s", "-", "Successful-source protocol"),
    "cnn_cift": (0.50, 0.075, 95, "p", "-", "CNN of an ImageNetV2 same-recipe pair"),
    "havuz": (0.746, 0.006, 170, ".", "-", "RobustBench pool pair"),
    "wrn_cift": (0.642, 0.006, 170, "v", "-", "pair with WRN-28-10"),
    "cift": (0.281, 0.006, 170, "o", "-", "own trained pair (setting and checkpoint by shape: o, p, s, D, *, x)"),
}
YAPI = {"ink": "#262A2A", "muted": "#5E6464", "frame": "#B9BFBE", "arrow": "#4A5050", "grid": "#E3E6E5",
        "band": "#EDEFEE", "kural": "#D3D8D7",
        "gri_orta": "#8A8F8E", "gri_acik": "#A8AEAD", "bant": "#E3D0BC", "dir_acik": "#DCDCDC", "kosu": "#9FA8A7"}


def hx(L, C, h):
    r = O.from_oklch(L, C, h)
    return (r if isinstance(r, str) else r[0]).upper()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ent = {k: hx(*v[:3]) for k, v in VARLIK.items()}
    mix = lambda h, t: "#" + "".join(f"{round(255 + (int(h[i:i+2], 16) - 255) * t):02X}" for i in (1, 3, 5))  # noqa: E731
    fills = {"kart": ("#F4F6F5", "#DADFDD"), "kart_beyaz": ("#FFFFFF", "#DADFDD"), "serit": ("#EDEFEE", "#EDEFEE"),
             "neutral": ("#F4F6F5", "#DADFDD"), "kutu": ("#F4F6F5", "#DADFDD")}
    for k in ("vit", "r224", "r32"):
        fills[f"m_{k}"] = (mix(ent[k], 0.42), ent[k])      # 3D faces: top = this fill, right and front darker
        fills[f"a_{k}"] = (mix(ent[k], 0.10), mix(ent[k], 0.40))
    # pastel card grounds by meaning; low chroma, neighbouring tones on a white page
    fills.update(k_vit=("#E9F3F1", "#C3DAD6"), k_cnn=("#F1F5E5", "#D4DEB8"), k_kayit=("#FAF1E7", "#E7D3BC"),
                 k_coz=("#F1EFF7", "#D3CEE2"), k_veri=("#F4F6F5", "#DADFDD"), k_vurgu=("#F8E9E0", "#C98A68"), bant=(YAPI["bant"], YAPI["bant"]))
    for i, h in enumerate(("#F4F2F8", "#D9D4E6", "#B5ADCB", "#8B81A9", "#5C5380"), 1):
        fills[f"isi_{i}"] = (h, h)
    fills["m_panel"] = (mix(ent["panel"], 0.40), ent["panel"])
    L = ["# adeb_sci_1 şekil v3 paleti; paper/figures_v3/_palet_v3.py üretir, elle düzenlenmez.",
         "# Gerekçe: iki model ailesi komşu iki tondur (çam yeşili-camgöbeği ve adaçayı yeşili); model olmayan her şey gridir.",
         "# Kart zeminleri anlam grubunu taşır: k_vit, k_cnn, k_kayit (kayıt ve protokol), k_coz (çözümleme), k_veri. Tek sıcak vurgu.",
         "# İkinci kanal: aile = işaret biçimi (üçgen ViT, daire ResNet-18 224, eşkenar dörtgen R32, kare panel);",
         "# dolu işaret = ImageNet başlatması, boş işaret = sıfırdan. Dolu/boş başka hiçbir şeyi kodlamaz:",
         "# betimsel ya da eşleşmeyen kestirim orta griyle, eşdeğerlik ve kayıt bandı tek tonla (bant),",
         "# dört koşullama protokolü yalnız bu işte kullanılan kuru gül tonlarıyla (prot_*) gösterilir; hepsi karedir ve şekilde adıyla etiketlidir;",
         "# cift, havuz ve wrn_cift yalnız spread_clean_gap şeklinin gruplarıdır (nötr tonlar, ayrım biçimle);",
         "# hücre ortalaması dik çizgiyle, kırpılmış eğitim (V-scr+) işaretin üstündeki çapraz çizgiyle gösterilir.",
         "paper: adeb_v3", "entities:"]
    for k, (l, c, h, m, ls, ad) in VARLIK.items():
        L += [f"  {k}:", f"    hex: '{ent[k]}'", f"    marker: '{m}'", f"    ls: '{ls}'", f"    label: '{ad}'",
              "    direct_label: true", f"    oklch: {{L: {O.oklch(ent[k])[0]:.3f}, C: {O.oklch(ent[k])[1]:.3f}, h: {h}}}"]
    L += ["structural:"] + [f"  {k}: '{v}'" for k, v in YAPI.items()]
    for k, (f, e) in fills.items():
        L += [f"  dolgu_{k}: '{f}'", f"  kenar_{k}: '{e}'"]
    L += ["fills:"] + [f"  {k}: ['{f}', '{e}']" for k, (f, e) in fills.items()]
    yaz(_v3.PALET, "\n".join(L) + "\n")

    olc = {"renkler": {}, "ciftler": []}
    print("| ad | hex | L | C | göreli luminans | beyaza kontrast |")
    for k, h in {**ent, **{"ink": YAPI["ink"], "muted": YAPI["muted"], "frame": YAPI["frame"]}}.items():
        l, c = O.oklch(h)[:2]
        r = dict(hex=h, L=round(l, 3), C=round(c, 3), lum=round(O.rel_lum(h), 3), kontrast=round(O.contrast_white(h), 2))
        olc["renkler"][k] = r
        print(f"| {k} | {h} | {r['L']} | {r['C']} | {r['lum']} | {r['kontrast']} |")
    print("| çift | ΔE00 | deutan | protan | tritan | ΔL* gri |")
    for a, b in list(itertools.combinations(("vit", "r224", "r32", "panel", "vurgu"), 2)) + list(itertools.combinations(("prot_raw", "prot_tc", "prot_bc", "prot_ss"), 2)) + [("prot_ss", "vurgu"), ("prot_bc", "vurgu"), ("prot_ss", "sym"), ("cnn_cift", "r224"), ("cnn_cift", "r32"), ("cnn_cift", "vit"), ("cnn_cift", "panel"), ("cnn_cift", "vurgu"), ("havuz", "wrn_cift"), ("wrn_cift", "cift")]:
        ra, rb = cvd.hex_to_rgb(ent[a]), cvd.hex_to_rgb(ent[b])
        de = lambda x, y: float(cvd.delta_e2000(cvd.rgb_to_lab(x), cvd.rgb_to_lab(y)))  # noqa: E731
        r = {"cift": f"{a} / {b}", "normal": de(ra, rb)}
        for t in ("deutan", "protan", "tritan"):
            r[t] = de(cvd.simulate(ra, t), cvd.simulate(rb, t))
        r["gri_dL"] = abs(cvd.lightness(ent[a]) - cvd.lightness(ent[b]))
        r = {k: (round(v, 1) if isinstance(v, float) else v) for k, v in r.items()}
        olc["ciftler"].append(r)
        print("| " + " | ".join(str(v) for v in r.values()) + " |")
    olc["bant_zemin_dL"] = {z: round(abs(cvd.lightness(YAPI["bant"]) - cvd.lightness(fills[z][0] if z in fills else "#FFFFFF")), 1) for z in ("beyaz", "k_kayit", "k_veri", "k_coz")}
    print("bant ΔL*", olc["bant_zemin_dL"])
    ka, kb = cvd.hex_to_rgb(YAPI["kosu"]), cvd.hex_to_rgb(YAPI["bant"])
    olc["kosu_bant"] = {"dE00": round(float(cvd.delta_e2000(cvd.rgb_to_lab(ka), cvd.rgb_to_lab(kb))), 1), "gri_dL": round(abs(cvd.lightness(YAPI["kosu"]) - cvd.lightness(YAPI["bant"])), 1),
                        "kart_dL": round(abs(cvd.lightness(YAPI["kosu"]) - cvd.lightness(fills["k_veri"][0])), 1)}
    print("kosu / bant", olc["kosu_bant"])
    yaz(f"{_v3.V3}/qc/palet_olcum.json", json.dumps(olc, indent=1, ensure_ascii=False) + "\n")
    from motor.figspec import palette
    palette.load(_v3.PALET)
    print("palette binding: OK")


if __name__ == "__main__":
    main()

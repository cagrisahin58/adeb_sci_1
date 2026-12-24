# Döküm: 17 şekil

Yollar depo köküne göredir. Girdi dosyaları paper/manuscript/main.tex:48,147,148,149,150,151,152,153,154 satırlarındaki sırayla okundu; % yorumları atıldı.
Atıf sayısı geçiş sayısıdır (aynı satırda yinelenen etiket her seferinde sayılır); figure ve table altyazısı içindeki atıflar sayılmadı.
Panel sayısı fig.json'daki panels çiftinin çarpımıdır. Kaynak sayısı kanit.json degerler listesindeki benzersiz dosya sayısıdır.
Özet tablodaki sayıların kaynak satırları ilgili şekil bölümündedir.

| N | etiket | ortam | dosya:satır (includegraphics) | panel v1 | panel v2 | atıf | kaynak v1 | kaynak v2 |
|---|---|---|---|---|---|---|---|---|
| 1 | fig:study_overview | figure* | paper/manuscript/sections/03_methodology.tex:37 | 5 | 5 | 6 | 9 | 9 |
| 2 | fig:design_recipe | figure | paper/manuscript/sections/03_methodology.tex:102 | 6 | 6 | 3 | 2 | 2 |
| 3 | fig:decomposition_schematic | figure | paper/manuscript/sections/03_methodology.tex:148 | 4 | 4 | 1 | 2 | 2 |
| 4 | fig:panel_members | figure | paper/manuscript/sections/03_methodology.tex:202 | 2 | 2 | 1 | 5 | 5 |
| 5 | fig:registry_map | figure* | paper/manuscript/sections/03_methodology.tex:275 | 4 | 7 | 2 | 1 | 2 |
| 6 | fig:prereg_chain | figure* | paper/manuscript/sections/03_methodology.tex:306 | 3 | 3 | 3 | 5 | 5 |
| 7 | fig:source_gap_split | figure* | paper/manuscript/sections/04_experiments.tex:199 | 4 | 3 | 1 | 3 | 3 |
| 8 | fig:similarity_matrix | figure* | paper/manuscript/sections/04_experiments.tex:208 | 4 | 3 | 1 | 3 | 6 |
| 9 | fig:cells_interaction | figure | paper/manuscript/sections/04_experiments.tex:321 | 4 | 3 | 1 | 1 | 2 |
| 10 | fig:attack_side | figure | paper/manuscript/sections/04_experiments.tex:371 | 1 | 1 | 1 | 1 | 3 |
| 11 | fig:gradient_alignment | figure* | paper/manuscript/sections/04_experiments.tex:491 | 8 | 6 | 1 | 3 | 3 |
| 12 | fig:estimates_forest | figure | paper/manuscript/sections/04_experiments.tex:517 | 3 | 2 | 1 | 4 | 4 |
| 13 | fig:protocol_settings | figure | paper/manuscript/sections/04_experiments.tex:556 | 1 | 4 | 2 | 4 | 4 |
| 14 | fig:protocol_sets | figure | paper/manuscript/sections/04_experiments.tex:566 | 2 | 2 | 3 | 2 | 1 |
| 15 | fig:spread_clean_gap | figure | paper/manuscript/sections/04_experiments.tex:576 | 3 | 2 | 1 | 1 | 1 |
| 16 | fig:epsilon_sweep | figure | paper/manuscript/sections/07_appendix.tex:32 | 1 | 1 | 1 | 7 | 4 |
| 17 | fig:feature_degradation | figure | paper/manuscript/sections/07_appendix.tex:89 | 4 | 3 | 1 | 4 | 4 |

## Şekil 1, fig:study_overview

- Kök dosya adı: fig1_study_overview
- LaTeX ortamı: figure* (paper/manuscript/sections/03_methodology.tex:35)
- \includegraphics: paper/manuscript/sections/03_methodology.tex:37
  `\includegraphics[width=\textwidth]{../figures/fig1_study_overview.pdf}`
- Etiket: fig:study_overview (paper/manuscript/sections/03_methodology.tex:39)
- Altyazı (paper/manuscript/sections/03_methodology.tex:38):

```latex
\textbf{Study overview.} (a) Trained models, (b) Reference panels and (c) Matrices: the pair and the two-by-two design are attacked with PGD-10 against fixed panels of robust CNNs (members in Figure~\ref{fig:panel_members}). (d) Registered before measurement gives the test families; (e) Exact split and contrasts factors each matrix, split-half on the log scale. Colors: ViT-Tiny, both ResNet-18 pipelines, panel.
```

- \ref atıfları (altyazı dışı, 6 geçiş): paper/manuscript/sections/03_methodology.tex:28, paper/manuscript/sections/03_methodology.tex:56, paper/manuscript/sections/03_methodology.tex:175, paper/manuscript/sections/03_methodology.tex:189, paper/manuscript/sections/03_methodology.tex:189, paper/manuscript/sections/03_methodology.tex:264
- İlk atfın cümlesi (paper/manuscript/sections/03_methodology.tex:28):

```latex
A two-by-two design crosses architecture with ImageNet initialization, and every decision rule was registered before the runs it concerns (Figure~\ref{fig:study_overview}).
```

### fig.json v1

- kind = "double" (paper/figures/fig1_study_overview.fig.json:1373)
- panels = [1, 5] (paper/figures/fig1_study_overview.fig.json:1456)
- naming_step = 7 (paper/figures/fig1_study_overview.fig.json:115)
- naming_kind = "karma" (paper/figures/fig1_study_overview.fig.json:116)
- panel sayısı (panels [satır, sütun] çarpımı): 5 (paper/figures/fig1_study_overview.fig.json:1456)
- sayfa boyu: page_mm = [177.588, 136.102] (paper/figures/fig1_study_overview.fig.json:1451)

### fig.json v2

- kind = "double" (paper/figures_v2/fig1_study_overview.fig.json:4341)
- panels = [1, 5] (paper/figures_v2/fig1_study_overview.fig.json:4512)
- naming_step = 5 (paper/figures_v2/fig1_study_overview.fig.json:116)
- naming_kind = "harf" (paper/figures_v2/fig1_study_overview.fig.json:117)
- panel sayısı (panels [satır, sütun] çarpımı): 5 (paper/figures_v2/fig1_study_overview.fig.json:4512)
- sayfa boyu: page_mm = [177.588, 106.045] (paper/figures_v2/fig1_study_overview.fig.json:4507)

### kanit.json v1

- degerler sayısı: 22 (paper/figures/fig1_study_overview.kanit.json:4)
- benzersiz kaynak sayısı: 9 (paper/figures/fig1_study_overview.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_b10_gradyan/mantel_cifar10.json | 1 (paper/figures/fig1_study_overview.kanit.json:8) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_cifar100.json | 1 (paper/figures/fig1_study_overview.kanit.json:16) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_imagenetv2.json | 2 (paper/figures/fig1_study_overview.kanit.json:24) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu.json | 7 (paper/figures/fig1_study_overview.kanit.json:32) | var | hayır |
| raporlar/konsey_2026-10-29/hucre_tablosu_b9.json | 4 (paper/figures/fig1_study_overview.kanit.json:88) | var | hayır |
| raporlar/konsey_2026-10-29/hucre_tablosu_b8.json | 4 (paper/figures/fig1_study_overview.kanit.json:120) | var | hayır |
| results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json | 1 (paper/figures/fig1_study_overview.kanit.json:136) | var | evet |
| data/cifar-10-batches-py/test_batch | 1 (paper/figures/fig1_study_overview.kanit.json:173) | var | hayır |
| data/cifar-100-python/test | 1 (paper/figures/fig1_study_overview.kanit.json:186) | var | hayır |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_b10_gradyan/mantel_cifar10.json
  - `len(modeller_ortak)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 8)
- results/q1/konsey_b10_gradyan/mantel_cifar100.json
  - `len(modeller_ortak)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 16)
- results/q1/konsey_b10_gradyan/mantel_imagenetv2.json
  - `len(modeller_ortak)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 24)
  - `len(modeller_ortak) - count(birincil_panel)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 160)
- raporlar/konsey_2026-10-29/hucre_tablosu.json
  - `count over modeller.<m> (hucre / birincil_panel / ikincil_panel)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 32)
- raporlar/konsey_2026-10-29/hucre_tablosu_b9.json
  - `count over modeller.<m> (hucre / birincil_panel / ikincil_panel)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 88)
- raporlar/konsey_2026-10-29/hucre_tablosu_b8.json
  - `count over modeller.<m> (hucre / birincil_panel / ikincil_panel)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 120)
- results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json
  - `len(b2.F_B2.K-a.ciftler)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 136)
- data/cifar-10-batches-py/test_batch
  - `b'data'[0:4] (pickle)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 173)
- data/cifar-100-python/test
  - `b'data'[0:4] (pickle)` (paper/figures/fig1_study_overview.kanit.json, kaynak satırı 186)

### kanit.json v2

- degerler sayısı: 22 (paper/figures_v2/fig1_study_overview.kanit.json:4)
- benzersiz kaynak sayısı: 9 (paper/figures_v2/fig1_study_overview.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_b10_gradyan/mantel_cifar10.json | 1 (paper/figures_v2/fig1_study_overview.kanit.json:8) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_cifar100.json | 1 (paper/figures_v2/fig1_study_overview.kanit.json:16) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_imagenetv2.json | 2 (paper/figures_v2/fig1_study_overview.kanit.json:24) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu.json | 7 (paper/figures_v2/fig1_study_overview.kanit.json:32) | var | hayır |
| raporlar/konsey_2026-10-29/hucre_tablosu_b9.json | 4 (paper/figures_v2/fig1_study_overview.kanit.json:88) | var | hayır |
| raporlar/konsey_2026-10-29/hucre_tablosu_b8.json | 4 (paper/figures_v2/fig1_study_overview.kanit.json:120) | var | hayır |
| results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json | 1 (paper/figures_v2/fig1_study_overview.kanit.json:136) | var | evet |
| data/cifar-10-batches-py/test_batch | 1 (paper/figures_v2/fig1_study_overview.kanit.json:173) | var | hayır |
| data/cifar-100-python/test | 1 (paper/figures_v2/fig1_study_overview.kanit.json:186) | var | hayır |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 2, fig:design_recipe

- Kök dosya adı: fig2_design_recipe
- LaTeX ortamı: figure (paper/manuscript/sections/03_methodology.tex:100)
- \includegraphics: paper/manuscript/sections/03_methodology.tex:102
  `\includegraphics[width=\columnwidth]{../figures/fig2_design_recipe.pdf}`
- Etiket: fig:design_recipe (paper/manuscript/sections/03_methodology.tex:104)
- Altyazı (paper/manuscript/sections/03_methodology.tex:103):

```latex
\textbf{Architecture-by-initialization design.} On CIFAR-10 the row strips ViT-Tiny and ResNet-18 cross the column strips scratch (random init.) and ImageNet init.; each cell gives its clean stage (epochs, learning rate) and seeds, existing runs from the original pair, new ones from block B3. The R32 bridge keeps its own recipe; the AT strip is the adversarial recipe of the four cells.
```

- \ref atıfları (altyazı dışı, 3 geçiş): paper/manuscript/sections/03_methodology.tex:83, paper/manuscript/sections/03_methodology.tex:96, paper/manuscript/sections/04_experiments.tex:220
- İlk atfın cümlesi (paper/manuscript/sections/03_methodology.tex:83):

```latex
Clean training of R32 and ViT-Tiny uses cosine annealing~\cite{loshchilov2016sgdr}, with SGD (weight decay $5\times10^{-4}$) for the CNN and AdamW~\cite{loshchilov2017decoupled} (weight decay 0.05) for the ViT, and adversarial fine-tuning follows with a cosine schedule; the epochs, learning rates, batch sizes and seeds of every run are given in Figure~\ref{fig:design_recipe}.
```

### fig.json v1

- kind = "single" (paper/figures/fig2_design_recipe.fig.json:471)
- panels = [1, 6] (paper/figures/fig2_design_recipe.fig.json:530)
- naming_step = 4 (paper/figures/fig2_design_recipe.fig.json:115)
- naming_kind = "serit" (paper/figures/fig2_design_recipe.fig.json:116)
- panel sayısı (panels [satır, sütun] çarpımı): 6 (paper/figures/fig2_design_recipe.fig.json:530)
- sayfa boyu: page_mm = [85.302, 88.053] (paper/figures/fig2_design_recipe.fig.json:525)

### fig.json v2

- kind = "single" (paper/figures_v2/fig2_design_recipe.fig.json:1458)
- panels = [1, 6] (paper/figures_v2/fig2_design_recipe.fig.json:1569)
- naming_step = 6 (paper/figures_v2/fig2_design_recipe.fig.json:94)
- naming_kind = "serit" (paper/figures_v2/fig2_design_recipe.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 6 (paper/figures_v2/fig2_design_recipe.fig.json:1569)
- sayfa boyu: page_mm = [85.302, 117.475] (paper/figures_v2/fig2_design_recipe.fig.json:1564)

### kanit.json v1

- degerler sayısı: 94 (paper/figures/fig2_design_recipe.kanit.json:4)
- benzersiz kaynak sayısı: 2 (paper/figures/fig2_design_recipe.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_b3_tarif.json | 93 (paper/figures/fig2_design_recipe.kanit.json:12) | var | evet |
| src/models/r224.py | 1 (paper/figures/fig2_design_recipe.kanit.json:769) | var | hayır |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_b3_tarif.json
  - `hucreler.V-scr.tohumlar` (paper/figures/fig2_design_recipe.kanit.json, kaynak satırı 12)
  - `hucreler.V-scr.kosular.sablon.temiz.epok_bayragi` (paper/figures/fig2_design_recipe.kanit.json, kaynak satırı 20)
  - `hucreler.V-scr.kosular.sablon.temiz.eniyileyici_eniyileyici` (paper/figures/fig2_design_recipe.kanit.json, kaynak satırı 28)
- src/models/r224.py
  - `line 105 (docstring, 'NxN stem')` (paper/figures/fig2_design_recipe.kanit.json, kaynak satırı 769)

### kanit.json v2

- degerler sayısı: 94 (paper/figures_v2/fig2_design_recipe.kanit.json:4)
- benzersiz kaynak sayısı: 2 (paper/figures_v2/fig2_design_recipe.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_b3_tarif.json | 93 (paper/figures_v2/fig2_design_recipe.kanit.json:12) | var | evet |
| src/models/r224.py | 1 (paper/figures_v2/fig2_design_recipe.kanit.json:769) | var | hayır |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 3, fig:decomposition_schematic

- Kök dosya adı: fig3_decomposition_schematic
- LaTeX ortamı: figure (paper/manuscript/sections/03_methodology.tex:146)
- \includegraphics: paper/manuscript/sections/03_methodology.tex:148
  `\includegraphics[width=\columnwidth]{../figures/fig3_decomposition_schematic.pdf}`
- Etiket: fig:decomposition_schematic (paper/manuscript/sections/03_methodology.tex:150)
- Altyazı (paper/manuscript/sections/03_methodology.tex:149):

```latex
\textbf{Decomposition used throughout.} Top to bottom, the chevrons per pair $(i, j)$, panel mean and R minus V mark three steps: the log target-correct rate splits exactly into vulnerability, similarity and half a directional residual; panel averages give $\sigma$ and $\rho$; the source gap $G$ splits into symmetric and directional parts. $T(i, j)$ stands for $T_{ij}$, likewise for $w$, $\simt$, $r$.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/03_methodology.tex:143
- İlk atfın cümlesi (paper/manuscript/sections/03_methodology.tex:143):

```latex
Without $r$, $T_{ij} = w_j\simt_{ij}$ is the quasi-symmetry model of Caussinus~\cite{caussinus1965contribution} (Section~\ref{subsec:rw_decomposition}) with the column effect fixed at a measured value, close to two of the three factors of Demontis et al.~\cite{demontis2019adversarial}, target vulnerability and gradient alignment; their third, surrogate complexity, is absorbed as Proposition~\ref{prop:identifiability}(d) describes (Figure~\ref{fig:decomposition_schematic}).
```

### fig.json v1

- kind = "single" (paper/figures/fig3_decomposition_schematic.fig.json:196)
- panels = [1, 4] (paper/figures/fig3_decomposition_schematic.fig.json:243)
- naming_step = 2 (paper/figures/fig3_decomposition_schematic.fig.json:104)
- naming_kind = "akis" (paper/figures/fig3_decomposition_schematic.fig.json:105)
- panel sayısı (panels [satır, sütun] çarpımı): 4 (paper/figures/fig3_decomposition_schematic.fig.json:243)
- sayfa boyu: page_mm = [85.302, 94.403] (paper/figures/fig3_decomposition_schematic.fig.json:238)

### fig.json v2

- kind = "single" (paper/figures_v2/fig3_decomposition_schematic.fig.json:332)
- panels = [1, 4] (paper/figures_v2/fig3_decomposition_schematic.fig.json:398)
- naming_step = 2 (paper/figures_v2/fig3_decomposition_schematic.fig.json:105)
- naming_kind = "akis" (paper/figures_v2/fig3_decomposition_schematic.fig.json:106)
- panel sayısı (panels [satır, sütun] çarpımı): 4 (paper/figures_v2/fig3_decomposition_schematic.fig.json:398)
- sayfa boyu: page_mm = [85.302, 121.708] (paper/figures_v2/fig3_decomposition_schematic.fig.json:393)

### kanit.json v1

- degerler sayısı: 3 (paper/figures/fig3_decomposition_schematic.kanit.json:4)
- benzersiz kaynak sayısı: 2 (paper/figures/fig3_decomposition_schematic.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| paper/figures/konsey/fig_decomposition_schematic.py | 2 (paper/figures/fig3_decomposition_schematic.kanit.json:8) | var | hayır |
| paper/figures/konsey/fig_decomposition_schematic.kanit.json | 1 (paper/figures/fig3_decomposition_schematic.kanit.json:24) | var | hayır |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- paper/figures/konsey/fig_decomposition_schematic.py
  - `identity_check(seed=20261031, trials=200)[0]` (paper/figures/fig3_decomposition_schematic.kanit.json, kaynak satırı 8)
  - `identity_check(seed=20261031, trials=200)[1]` (paper/figures/fig3_decomposition_schematic.kanit.json, kaynak satırı 16)
- paper/figures/konsey/fig_decomposition_schematic.kanit.json
  - `cizilen_degerler.veri` (paper/figures/fig3_decomposition_schematic.kanit.json, kaynak satırı 24)

### kanit.json v2

- degerler sayısı: 3 (paper/figures_v2/fig3_decomposition_schematic.kanit.json:4)
- benzersiz kaynak sayısı: 2 (paper/figures_v2/fig3_decomposition_schematic.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| paper/figures/konsey/fig_decomposition_schematic.py | 2 (paper/figures_v2/fig3_decomposition_schematic.kanit.json:8) | var | hayır |
| paper/manuscript/sections/03_methodology.tex | 1 (paper/figures_v2/fig3_decomposition_schematic.kanit.json:24) | var | hayır |

v2 kaynak listesi v1'den farklı:

- yalnız v1'de: paper/figures/konsey/fig_decomposition_schematic.kanit.json
- yalnız v2'de: paper/manuscript/sections/03_methodology.tex

## Şekil 4, fig:panel_members

- Kök dosya adı: fig4_panel_members
- LaTeX ortamı: figure (paper/manuscript/sections/03_methodology.tex:200)
- \includegraphics: paper/manuscript/sections/03_methodology.tex:202
  `\includegraphics[width=\columnwidth]{../figures/fig4_panel_members.pdf}`
- Etiket: fig:panel_members (paper/manuscript/sections/03_methodology.tex:204)
- Altyazı (paper/manuscript/sections/03_methodology.tex:203):

```latex
\textbf{Reference panel members.} The top block, CIFAR-10 and CIFAR-100, gives each RobustBench identifier its role in the C10 and C100 columns and marks ResNet-18 variants in the R18 column. The bottom block, ImageNetV2, lists the CNN panel and the secondary XCiT-S12 on the left, and the transformer pairs and the unpaired ViT-B of Mo et al. on the right.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/03_methodology.tex:189
- İlk atfın cümlesi (paper/manuscript/sections/03_methodology.tex:189):

```latex
Panel members come from RobustBench~\cite{croce2021robustbench}, each panel was frozen before its transfer cells were computed, and Figure~\ref{fig:panel_members} lists every member by identifier; the CIFAR members come from~\cite{wong2020fast, engstrom2019robustness, carmon2019unlabeled, gowal2020uncovering, sehwag2022robust, addepalli2022efficient, rade2022reducing, rice2020overfitting, pang2022robustness, wang2023better, jia2022lasat, debenedetti2023light, hendrycks2019using}.
```

### fig.json v1

- kind = "single" (paper/figures/fig4_panel_members.fig.json:119)
- panels = [1, 2] (paper/figures/fig4_panel_members.fig.json:153)
- naming_step = 4 (paper/figures/fig4_panel_members.fig.json:106)
- naming_kind = "serit" (paper/figures/fig4_panel_members.fig.json:107)
- panel sayısı (panels [satır, sütun] çarpımı): 2 (paper/figures/fig4_panel_members.fig.json:153)
- sayfa boyu: page_mm = [85.302, 109.008] (paper/figures/fig4_panel_members.fig.json:148)

### fig.json v2

- kind = "single" (paper/figures_v2/fig4_panel_members.fig.json:107)
- panels = [1, 2] (paper/figures_v2/fig4_panel_members.fig.json:164)
- naming_step = 4 (paper/figures_v2/fig4_panel_members.fig.json:94)
- naming_kind = "serit" (paper/figures_v2/fig4_panel_members.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 2 (paper/figures_v2/fig4_panel_members.fig.json:164)
- sayfa boyu: page_mm = [85.302, 113.03] (paper/figures_v2/fig4_panel_members.fig.json:159)

### kanit.json v1

- degerler sayısı: 40 (paper/figures/fig4_panel_members.kanit.json:4)
- benzersiz kaynak sayısı: 5 (paper/figures/fig4_panel_members.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| raporlar/konsey_2026-10-29/hucre_tablosu.json | 10 (paper/figures/fig4_panel_members.kanit.json:12) | var | hayır |
| results/q1/konsey_ek_masa/a10_panel.json | 7 (paper/figures/fig4_panel_members.kanit.json:20) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu_b9.json | 8 (paper/figures/fig4_panel_members.kanit.json:152) | var | hayır |
| raporlar/konsey_2026-10-29/hucre_tablosu_b8.json | 12 (paper/figures/fig4_panel_members.kanit.json:236) | var | hayır |
| results/q1/konsey_b8_imagenetv2/b8_betimsel.json | 3 (paper/figures/fig4_panel_members.kanit.json:329) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- raporlar/konsey_2026-10-29/hucre_tablosu.json
  - `hucre_tablosu:Addepalli2022Efficient_RN18; hucre_tablosu_b9:C100_Addepalli2022Efficient_RN18 -> modeller.<m>.{birincil_panel, ikincil_panel, aile}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 12)
  - `hucre_tablosu:Rade2021Helper_R18_ddpm; hucre_tablosu_b9:C100_Rade2021Helper_R18_ddpm -> modeller.<m>.{birincil_panel, ikincil_panel, aile}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 32)
  - `hucre_tablosu:Wong2020Fast -> modeller.<m>.{birincil_panel, ikincil_panel, aile}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 52)
- results/q1/konsey_ek_masa/a10_panel.json
  - `mimari_dogrulama.modeller.Addepalli2022Efficient_RN18.resnet18_turevi` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 20)
  - `mimari_dogrulama.modeller.Rade2021Helper_R18_ddpm.resnet18_turevi` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 40)
  - `mimari_dogrulama.modeller.Wong2020Fast.resnet18_turevi` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 60)
- raporlar/konsey_2026-10-29/hucre_tablosu_b9.json
  - `hucre_tablosu_b9:C100_Rice2020Overfitting -> modeller.<m>.{birincil_panel, ikincil_panel, aile}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 152)
  - `hucre_tablosu_b9:C100_Sehwag2021Proxy -> modeller.<m>.{birincil_panel, ikincil_panel, aile}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 164)
  - `hucre_tablosu_b9:C100_Pang2022Robustness_WRN28_10 -> modeller.<m>.{birincil_panel, ikincil_panel, aile}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 176)
- raporlar/konsey_2026-10-29/hucre_tablosu_b8.json
  - `modeller.IN_Salman2020Do_R18.{birincil_panel, ikincil_panel, aile, kontrol_noktasi}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 236)
  - `modeller.IN_Salman2020Do_R50.{birincil_panel, ikincil_panel, aile, kontrol_noktasi}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 248)
  - `modeller.IN_Salman2020Do_50_2.{birincil_panel, ikincil_panel, aile, kontrol_noktasi}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 260)
- results/q1/konsey_b8_imagenetv2/b8_betimsel.json
  - `ciftler[0].{cift, cnn, donusturucu, satir}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 329)
  - `ciftler[1].{cift, cnn, donusturucu, satir}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 350)
  - `ciftler[2].{cift, cnn, donusturucu, satir}` (paper/figures/fig4_panel_members.kanit.json, kaynak satırı 371)

### kanit.json v2

- degerler sayısı: 40 (paper/figures_v2/fig4_panel_members.kanit.json:4)
- benzersiz kaynak sayısı: 5 (paper/figures_v2/fig4_panel_members.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| raporlar/konsey_2026-10-29/hucre_tablosu.json | 10 (paper/figures_v2/fig4_panel_members.kanit.json:12) | var | hayır |
| results/q1/konsey_ek_masa/a10_panel.json | 7 (paper/figures_v2/fig4_panel_members.kanit.json:20) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu_b9.json | 8 (paper/figures_v2/fig4_panel_members.kanit.json:152) | var | hayır |
| raporlar/konsey_2026-10-29/hucre_tablosu_b8.json | 12 (paper/figures_v2/fig4_panel_members.kanit.json:236) | var | hayır |
| results/q1/konsey_b8_imagenetv2/b8_betimsel.json | 3 (paper/figures_v2/fig4_panel_members.kanit.json:321) | var | evet |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 5, fig:registry_map

- Kök dosya adı: fig5_registry_map
- LaTeX ortamı: figure* (paper/manuscript/sections/03_methodology.tex:273)
- \includegraphics: paper/manuscript/sections/03_methodology.tex:275
  `\includegraphics[width=\textwidth]{../figures/fig5_registry_map.pdf}`
- Etiket: fig:registry_map (paper/manuscript/sections/03_methodology.tex:277)
- Altyazı (paper/manuscript/sections/03_methodology.tex:276):

```latex
\textbf{Registered tests and decision rules.} Rows are grouped by Family; Test and quantity names each test, Pre-registered values places the predicted size and falsification threshold on the row's own scale with the equivalence band, and Falsified if states the refutation rule. Holm correction is per family; ImageNetV2 rows are descriptive. B5, B6 and B8 are registration block labels.
```

- \ref atıfları (altyazı dışı, 2 geçiş): paper/manuscript/sections/03_methodology.tex:264, paper/manuscript/sections/04_experiments.tex:19
- İlk atfın cümlesi (paper/manuscript/sections/03_methodology.tex:264):

```latex
Tests form the registered families of Figure~\ref{fig:study_overview}(d), with Holm correction at $\alpha = 0.05$ within each family (Figure~\ref{fig:registry_map}).
```

### fig.json v1

- kind = "double" (paper/figures/fig5_registry_map.fig.json:127)
- panels = [1, 4] (paper/figures/fig5_registry_map.fig.json:161)
- naming_step = 4 (paper/figures/fig5_registry_map.fig.json:106)
- naming_kind = "serit" (paper/figures/fig5_registry_map.fig.json:107)
- panel sayısı (panels [satır, sütun] çarpımı): 4 (paper/figures/fig5_registry_map.fig.json:161)
- sayfa boyu: page_mm = [177.588, 91.44] (paper/figures/fig5_registry_map.fig.json:156)

### fig.json v2

- kind = "double" (paper/figures_v2/fig5_registry_map.fig.json:129)
- panels = [1, 7] (paper/figures_v2/fig5_registry_map.fig.json:176)
- naming_step = 3 (paper/figures_v2/fig5_registry_map.fig.json:96)
- naming_kind = "rakam" (paper/figures_v2/fig5_registry_map.fig.json:97)
- panel sayısı (panels [satır, sütun] çarpımı): 7 (paper/figures_v2/fig5_registry_map.fig.json:176)
- sayfa boyu: page_mm = [177.588, 109.432] (paper/figures_v2/fig5_registry_map.fig.json:171)

### kanit.json v1

- degerler sayısı: 32 (paper/figures/fig5_registry_map.kanit.json:4)
- benzersiz kaynak sayısı: 1 (paper/figures/fig5_registry_map.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_kayit_kurallari.json | 32 (paper/figures/fig5_registry_map.kanit.json:8) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_kayit_kurallari.json
  - `sabitler.DELTA.deger` (paper/figures/fig5_registry_map.kanit.json, kaynak satırı 8)
  - `sabitler.ALFA.deger` (paper/figures/fig5_registry_map.kanit.json, kaynak satırı 16)
  - `sinamalar.0.ongorulen_buyukluk.deger` (paper/figures/fig5_registry_map.kanit.json, kaynak satırı 24)

### kanit.json v2

- degerler sayısı: 33 (paper/figures_v2/fig5_registry_map.kanit.json:4)
- benzersiz kaynak sayısı: 2 (paper/figures_v2/fig5_registry_map.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_kayit_kurallari.json | 32 (paper/figures_v2/fig5_registry_map.kanit.json:8) | var | evet |
| paper/manuscript/sections/03_methodology.tex | 1 (paper/figures_v2/fig5_registry_map.kanit.json:279) | var | hayır |

v2 kaynak listesi v1'den farklı:

- yalnız v1'de: yok
- yalnız v2'de: paper/manuscript/sections/03_methodology.tex

## Şekil 6, fig:prereg_chain

- Kök dosya adı: fig6_prereg_chain
- LaTeX ortamı: figure* (paper/manuscript/sections/03_methodology.tex:304)
- \includegraphics: paper/manuscript/sections/03_methodology.tex:306
  `\includegraphics[width=\textwidth]{../figures/fig6_prereg_chain.pdf}`
- Etiket: fig:prereg_chain (paper/manuscript/sections/03_methodology.tex:308)
- Altyazı (paper/manuscript/sections/03_methodology.tex:307):

```latex
\textbf{Pre-registration chain.} Seen beforehand lists the data looked at before registration; Main registration: B2-B6 and Supplement: B8-B10, the addendum of the text, give each block's models, images and cells. Arrows carry the freeze dates (October 2026), commits and registration digest prefix; the strip Added after the fact names the two analyses produced after the results.
```

- \ref atıfları (altyazı dışı, 3 geçiş): paper/manuscript/sections/03_methodology.tex:295, paper/manuscript/sections/03_methodology.tex:298, paper/manuscript/sections/04z_computational.tex:25
- İlk atfın cümlesi (paper/manuscript/sections/03_methodology.tex:295):

```latex
The main registration (panel tests, two-by-two design, attack side, masking) was frozen on 29 October 2026 before any of these runs, and an addendum (CIFAR-100, ImageNetV2, gradient alignment) on 30 October 2026 before any of its matrices or gradients was computed (Figure~\ref{fig:prereg_chain}).
```

### fig.json v1

- kind = "double" (paper/figures/fig6_prereg_chain.fig.json:143)
- panels = [1, 3] (paper/figures/fig6_prereg_chain.fig.json:177)
- naming_step = 2 (paper/figures/fig6_prereg_chain.fig.json:126)
- naming_kind = "akis" (paper/figures/fig6_prereg_chain.fig.json:127)
- panel sayısı (panels [satır, sütun] çarpımı): 3 (paper/figures/fig6_prereg_chain.fig.json:177)
- sayfa boyu: page_mm = [177.588, 65.405] (paper/figures/fig6_prereg_chain.fig.json:172)

### fig.json v2

- kind = "double" (paper/figures_v2/fig6_prereg_chain.fig.json:116)
- panels = [1, 3] (paper/figures_v2/fig6_prereg_chain.fig.json:163)
- naming_step = 2 (paper/figures_v2/fig6_prereg_chain.fig.json:103)
- naming_kind = "akis" (paper/figures_v2/fig6_prereg_chain.fig.json:104)
- panel sayısı (panels [satır, sütun] çarpımı): 3 (paper/figures_v2/fig6_prereg_chain.fig.json:163)
- sayfa boyu: page_mm = [177.588, 66.252] (paper/figures_v2/fig6_prereg_chain.fig.json:158)

### kanit.json v1

- degerler sayısı: 77 (paper/figures/fig6_prereg_chain.kanit.json:4)
- benzersiz kaynak sayısı: 5 (paper/figures/fig6_prereg_chain.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_zaman_cizelgesi.json | 72 (paper/figures/fig6_prereg_chain.kanit.json:8) | var | evet |
| results/C1_REFERANS_FOYU.md (json'da ham: `results\C1_REFERANS_FOYU.md`) | 1 (paper/figures/fig6_prereg_chain.kanit.json:584) | var | evet |
| raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md | 1 (paper/figures/fig6_prereg_chain.kanit.json:595) | var | hayır |
| raporlar/konsey_2026-10-29/ON_KAYIT_EK_B8_B10_2026-10-30.md | 1 (paper/figures/fig6_prereg_chain.kanit.json:606) | var | hayır |
| results/q1_research/ONKAYIT_SAPMALAR.md | 2 (paper/figures/fig6_prereg_chain.kanit.json:614) | var | hayır |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_zaman_cizelgesi.json
  - `kayit_oncesi_gorulen_veriler.ek` (paper/figures/fig6_prereg_chain.kanit.json, kaynak satırı 8)
  - `dondurma.on_kayit.commit` (paper/figures/fig6_prereg_chain.kanit.json, kaynak satırı 16)
  - `dondurma.on_kayit.utc` (paper/figures/fig6_prereg_chain.kanit.json, kaynak satırı 24)
- results/C1_REFERANS_FOYU.md
  - `line 1686` (paper/figures/fig6_prereg_chain.kanit.json, kaynak satırı 584)
- raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md
  - `line 7` (paper/figures/fig6_prereg_chain.kanit.json, kaynak satırı 595)
- raporlar/konsey_2026-10-29/ON_KAYIT_EK_B8_B10_2026-10-30.md
  - `lines 9, 9` (paper/figures/fig6_prereg_chain.kanit.json, kaynak satırı 606)
- results/q1_research/ONKAYIT_SAPMALAR.md
  - `results/q1_research/ONKAYIT_SAPMALAR.md:67` (paper/figures/fig6_prereg_chain.kanit.json, kaynak satırı 614)
  - `results/q1_research/ONKAYIT_SAPMALAR.md:75` (paper/figures/fig6_prereg_chain.kanit.json, kaynak satırı 622)

### kanit.json v2

- degerler sayısı: 77 (paper/figures_v2/fig6_prereg_chain.kanit.json:4)
- benzersiz kaynak sayısı: 5 (paper/figures_v2/fig6_prereg_chain.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_zaman_cizelgesi.json | 72 (paper/figures_v2/fig6_prereg_chain.kanit.json:8) | var | evet |
| results/C1_REFERANS_FOYU.md | 1 (paper/figures_v2/fig6_prereg_chain.kanit.json:584) | var | evet |
| raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md | 1 (paper/figures_v2/fig6_prereg_chain.kanit.json:596) | var | hayır |
| raporlar/konsey_2026-10-29/ON_KAYIT_EK_B8_B10_2026-10-30.md | 1 (paper/figures_v2/fig6_prereg_chain.kanit.json:608) | var | hayır |
| results/q1_research/ONKAYIT_SAPMALAR.md | 2 (paper/figures_v2/fig6_prereg_chain.kanit.json:616) | var | hayır |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 7, fig:source_gap_split

- Kök dosya adı: fig7_source_gap_split
- LaTeX ortamı: figure* (paper/manuscript/sections/04_experiments.tex:197)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:199
  `\includegraphics[width=\textwidth]{../figures/fig7_source_gap_split.pdf}`
- Etiket: fig:source_gap_split (paper/manuscript/sections/04_experiments.tex:201)
- Altyazı (paper/manuscript/sections/04_experiments.tex:200):

```latex
\textbf{Source gap split into symmetric and directional parts.} Per seed pair on CIFAR-10 and CIFAR-100 and per same-recipe pair on ImageNetV2 (descriptive, open markers): green symmetric part, orange directional part, black diamond total $G$, share $q$ at the right. A dashed open part narrows the gap, so $q$ exceeds one; the third ImageNetV2 pair falls below the registered $0.10$ threshold.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/04_experiments.tex:141
- İlk atfın cümlesi (paper/manuscript/sections/04_experiments.tex:141):

```latex
The mean symmetric share is $q = 0.936$ with a 90\% interval of $[0.925, 0.948]$, every seed clears the predicted $0.75$, and K-a is supported (CIFAR-10 panel of Figure~\ref{fig:source_gap_split}).
```

### fig.json v1

- kind = "double" (paper/figures/fig7_source_gap_split.fig.json:12)
- panels = [1, 4] (paper/figures/fig7_source_gap_split.fig.json:13)
- naming_step = 4 (paper/figures/fig7_source_gap_split.fig.json:20)
- naming_kind = "serit" (paper/figures/fig7_source_gap_split.fig.json:21)
- panel sayısı (panels [satır, sütun] çarpımı): 4 (paper/figures/fig7_source_gap_split.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig7_source_gap_split.fig.json)
- figsize_in = [6.9893700013837, 2.716535433070866] (paper/figures/fig7_source_gap_split.fig.json:49)
- tuval_mm = [177.53, 69.0] (paper/figures/fig7_source_gap_split.kanit.json:1058)

### fig.json v2

- kind = "double" (paper/figures_v2/fig7_source_gap_split.fig.json:111)
- panels = [1, 3] (paper/figures_v2/fig7_source_gap_split.fig.json:165)
- naming_step = 4 (paper/figures_v2/fig7_source_gap_split.fig.json:94)
- naming_kind = "serit" (paper/figures_v2/fig7_source_gap_split.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 3 (paper/figures_v2/fig7_source_gap_split.fig.json:165)
- sayfa boyu: page_mm = [177.588, 75.353] (paper/figures_v2/fig7_source_gap_split.fig.json:160)

### kanit.json v1

- degerler sayısı: 37 (paper/figures/fig7_source_gap_split.kanit.json:4)
- benzersiz kaynak sayısı: 3 (paper/figures/fig7_source_gap_split.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_ayrisim_b2.json | 12 (paper/figures/fig7_source_gap_split.kanit.json:8) | var | evet |
| results/q1/konsey_b9_c100/b9_dondurulmus_b2.json | 12 (paper/figures/fig7_source_gap_split.kanit.json:116) | var | evet |
| results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json | 13 (paper/figures/fig7_source_gap_split.kanit.json:224) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_ayrisim_b2.json
  - `b2.F_B2.K-a.D[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 8)
  - `b2.F_B2.K-a.simetrik_pay[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 17)
  - `b2.F_B2.K-a.yonlu_pay[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 26)
- results/q1/konsey_b9_c100/b9_dondurulmus_b2.json
  - `b2.F_B2.K-a.D[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 116)
  - `b2.F_B2.K-a.simetrik_pay[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 125)
  - `b2.F_B2.K-a.yonlu_pay[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 134)
- results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json
  - `b2.F_B2.K-a.D[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 224)
  - `b2.F_B2.K-a.simetrik_pay[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 233)
  - `b2.F_B2.K-a.yonlu_pay[0]` (paper/figures/fig7_source_gap_split.kanit.json, kaynak satırı 242)

### kanit.json v2

- degerler sayısı: 37 (paper/figures_v2/fig7_source_gap_split.kanit.json:4)
- benzersiz kaynak sayısı: 3 (paper/figures_v2/fig7_source_gap_split.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_ayrisim_b2.json | 12 (paper/figures_v2/fig7_source_gap_split.kanit.json:8) | var | evet |
| results/q1/konsey_b9_c100/b9_dondurulmus_b2.json | 12 (paper/figures_v2/fig7_source_gap_split.kanit.json:104) | var | evet |
| results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json | 13 (paper/figures_v2/fig7_source_gap_split.kanit.json:200) | var | evet |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 8, fig:similarity_matrix

- Kök dosya adı: fig8_similarity_matrix
- LaTeX ortamı: figure* (paper/manuscript/sections/04_experiments.tex:206)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:208
  `\includegraphics[width=\textwidth]{../figures/fig8_similarity_matrix.pdf}`
- Etiket: fig:similarity_matrix (paper/manuscript/sections/04_experiments.tex:210)
- Altyazı (paper/manuscript/sections/04_experiments.tex:209):

```latex
\textbf{Pairwise symmetric similarity.} $\log\simt_{ij}$ (split-half, log scale) for all models on CIFAR-10, CIFAR-100 and ImageNetV2, ordered by family; five shades at joint quintiles, the blue ramp not coding the ResNet (R224), dark grey diagonal cells undefined. Seeds of the scratch-trained ViT-Tiny form a block of high mutual similarity, dissimilar to the CNN panel.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/04_experiments.tex:147
- İlk atfın cümlesi (paper/manuscript/sections/04_experiments.tex:147):

```latex
The mean pairwise $\log\simt$ between ViT seeds is $-0.443$, against $-0.489$ between the three ResNet-18 seeds, so the ViT runs form a block as tight as the ResNet runs, away from the CNNs (Figure~\ref{fig:similarity_matrix}).
```

### fig.json v1

- kind = "double" (paper/figures/fig8_similarity_matrix.fig.json:12)
- panels = [1, 4] (paper/figures/fig8_similarity_matrix.fig.json:13)
- naming_step = 4 (paper/figures/fig8_similarity_matrix.fig.json:20)
- naming_kind = "serit" (paper/figures/fig8_similarity_matrix.fig.json:21)
- panel sayısı (panels [satır, sütun] çarpımı): 4 (paper/figures/fig8_similarity_matrix.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig8_similarity_matrix.fig.json)
- figsize_in = [6.9893700013837, 2.2433070866141733] (paper/figures/fig8_similarity_matrix.fig.json:49)
- tuval_mm = [177.53, 56.98] (paper/figures/fig8_similarity_matrix.kanit.json:4205)

### fig.json v2

- kind = "double" (paper/figures_v2/fig8_similarity_matrix.fig.json:124)
- panels = [1, 3] (paper/figures_v2/fig8_similarity_matrix.fig.json:163)
- naming_step = 3 (paper/figures_v2/fig8_similarity_matrix.fig.json:107)
- naming_kind = "rakam" (paper/figures_v2/fig8_similarity_matrix.fig.json:108)
- panel sayısı (panels [satır, sütun] çarpımı): 3 (paper/figures_v2/fig8_similarity_matrix.fig.json:163)
- sayfa boyu: page_mm = [177.588, 77.682] (paper/figures_v2/fig8_similarity_matrix.fig.json:158)

### kanit.json v1

- degerler sayısı: 386 (paper/figures/fig8_similarity_matrix.kanit.json:4)
- benzersiz kaynak sayısı: 3 (paper/figures/fig8_similarity_matrix.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_b10_gradyan/mantel_cifar10.json | 190 (paper/figures/fig8_similarity_matrix.kanit.json:8) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_cifar100.json | 105 (paper/figures/fig8_similarity_matrix.kanit.json:1528) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_imagenetv2.json | 91 (paper/figures/fig8_similarity_matrix.kanit.json:2368) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_b10_gradyan/mantel_cifar10.json
  - `log_tau_matrisi[modeller_ortak.index('ViT_Tiny_AT_s2001')][modeller_ortak.index('ViT_Tiny_AT_s2002')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 8)
  - `log_tau_matrisi[modeller_ortak.index('ViT_Tiny_AT_s2001')][modeller_ortak.index('ViT_Tiny_AT_s2003')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 16)
  - `log_tau_matrisi[modeller_ortak.index('ViT_Tiny_AT_s2001')][modeller_ortak.index('V_IN_s2101')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 24)
- results/q1/konsey_b10_gradyan/mantel_cifar100.json
  - `log_tau_matrisi[modeller_ortak.index('C100_ViT_Tiny_AT_s2001')][modeller_ortak.index('C100_ViT_Tiny_AT_s2002')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 1528)
  - `log_tau_matrisi[modeller_ortak.index('C100_ViT_Tiny_AT_s2001')][modeller_ortak.index('C100_ViT_Tiny_AT_s2003')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 1536)
  - `log_tau_matrisi[modeller_ortak.index('C100_ViT_Tiny_AT_s2001')][modeller_ortak.index('C100_ResNet18_AT_s1001')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 1544)
- results/q1/konsey_b10_gradyan/mantel_imagenetv2.json
  - `log_tau_matrisi[modeller_ortak.index('IN_Singh_ViT-S-CvSt')][modeller_ortak.index('IN_Singh_ViT-B-CvSt')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 2368)
  - `log_tau_matrisi[modeller_ortak.index('IN_Singh_ViT-S-CvSt')][modeller_ortak.index('IN_Liu_Swin-B')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 2376)
  - `log_tau_matrisi[modeller_ortak.index('IN_Singh_ViT-S-CvSt')][modeller_ortak.index('IN_Mo_ViT-B')]` (paper/figures/fig8_similarity_matrix.kanit.json, kaynak satırı 2384)

### kanit.json v2

- degerler sayısı: 42 (paper/figures_v2/fig8_similarity_matrix.kanit.json:4)
- benzersiz kaynak sayısı: 6 (paper/figures_v2/fig8_similarity_matrix.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_b10_gradyan/mantel_cifar10.json | 13 (paper/figures_v2/fig8_similarity_matrix.kanit.json:8) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu.json | 7 (paper/figures_v2/fig8_similarity_matrix.kanit.json:64) | var | hayır |
| results/q1/konsey_b10_gradyan/mantel_cifar100.json | 7 (paper/figures_v2/fig8_similarity_matrix.kanit.json:120) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu_b9.json | 4 (paper/figures_v2/fig8_similarity_matrix.kanit.json:176) | var | hayır |
| results/q1/konsey_b10_gradyan/mantel_imagenetv2.json | 7 (paper/figures_v2/fig8_similarity_matrix.kanit.json:208) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu_b8.json | 4 (paper/figures_v2/fig8_similarity_matrix.kanit.json:264) | var | hayır |

v2 kaynak listesi v1'den farklı:

- yalnız v1'de: yok
- yalnız v2'de: raporlar/konsey_2026-10-29/hucre_tablosu.json, raporlar/konsey_2026-10-29/hucre_tablosu_b8.json, raporlar/konsey_2026-10-29/hucre_tablosu_b9.json

## Şekil 9, fig:cells_interaction

- Kök dosya adı: fig9_cells_interaction
- LaTeX ortamı: figure (paper/manuscript/sections/04_experiments.tex:319)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:321
  `\includegraphics[width=\columnwidth]{../figures/fig9_cells_interaction.pdf}`
- Etiket: fig:cells_interaction (paper/manuscript/sections/04_experiments.tex:323)
- Altyazı (paper/manuscript/sections/04_experiments.tex:322):

```latex
\textbf{Two-by-two cells on CIFAR-10.} Cell means (lines) and runs (markers), split-half, log scale. Panel similarity $\sigma$ (green title) gives $A(\sigma, \mathrm{scr}) = \Asig{scr}$ (H1) and $I(\sigma) = \Isig$ (H2); Direction $\rho$ (orange title) has the $\pm0.10$ equivalence band; Vulnerability $\omega = \log w$ has a grey title. R32 bridge runs sit on their own tick, and open markers are single runs.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/04_experiments.tex:223
- İlk atfın cümlesi (paper/manuscript/sections/04_experiments.tex:223):

```latex
On panel similarity the two ResNet cells are nearly identical, and ImageNet initialization moves only the ViT (Figure~\ref{fig:cells_interaction}).
```

### fig.json v1

- kind = "single" (paper/figures/fig9_cells_interaction.fig.json:12)
- panels = [1, 4] (paper/figures/fig9_cells_interaction.fig.json:13)
- naming_step = 4 (paper/figures/fig9_cells_interaction.fig.json:20)
- naming_kind = "renk" (paper/figures/fig9_cells_interaction.fig.json:21)
- panel sayısı (panels [satır, sütun] çarpımı): 4 (paper/figures/fig9_cells_interaction.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig9_cells_interaction.fig.json)
- figsize_in = [3.35787394492874, 4.7637795275590555] (paper/figures/fig9_cells_interaction.fig.json:62)
- tuval_mm = [85.29, 121.0] (paper/figures/fig9_cells_interaction.kanit.json:1332)

### fig.json v2

- kind = "single" (paper/figures_v2/fig9_cells_interaction.fig.json:111)
- panels = [1, 3] (paper/figures_v2/fig9_cells_interaction.fig.json:162)
- naming_step = 4 (paper/figures_v2/fig9_cells_interaction.fig.json:94)
- naming_kind = "serit" (paper/figures_v2/fig9_cells_interaction.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 3 (paper/figures_v2/fig9_cells_interaction.fig.json:162)
- sayfa boyu: page_mm = [85.302, 103.293] (paper/figures_v2/fig9_cells_interaction.fig.json:157)

### kanit.json v1

- degerler sayısı: 48 (paper/figures/fig9_cells_interaction.kanit.json:4)
- benzersiz kaynak sayısı: 1 (paper/figures/fig9_cells_interaction.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_ayrisim_b4.json | 48 (paper/figures/fig9_cells_interaction.kanit.json:8) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_ayrisim_b4.json
  - `b4.model_tablosu.ViT_Tiny_AT_s2001.yari_log.sigma` (paper/figures/fig9_cells_interaction.kanit.json, kaynak satırı 8)
  - `b4.model_tablosu.ViT_Tiny_AT_s2001.yari_log.rho` (paper/figures/fig9_cells_interaction.kanit.json, kaynak satırı 17)
  - `b4.model_tablosu.ViT_Tiny_AT_s2001.yari_log.omega` (paper/figures/fig9_cells_interaction.kanit.json, kaynak satırı 26)

### kanit.json v2

- degerler sayısı: 49 (paper/figures_v2/fig9_cells_interaction.kanit.json:4)
- benzersiz kaynak sayısı: 2 (paper/figures_v2/fig9_cells_interaction.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_ayrisim_b4.json | 48 (paper/figures_v2/fig9_cells_interaction.kanit.json:8) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu.json | 1 (paper/figures_v2/fig9_cells_interaction.kanit.json:392) | var | hayır |

v2 kaynak listesi v1'den farklı:

- yalnız v1'de: yok
- yalnız v2'de: raporlar/konsey_2026-10-29/hucre_tablosu.json

## Şekil 10, fig:attack_side

- Kök dosya adı: fig10_attack_side
- LaTeX ortamı: figure (paper/manuscript/sections/04_experiments.tex:369)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:371
  `\includegraphics[width=\columnwidth]{../figures/fig10_attack_side.pdf}`
- Etiket: fig:attack_side (paper/manuscript/sections/04_experiments.tex:373)
- Altyazı (paper/manuscript/sections/04_experiments.tex:372):

```latex
\textbf{Transfer by attack, per source.} Panel-mean log transfer $L(m)$ from each source under PGD-10, momentum PGD and, for ViT sources, token gradient regularization (TGR); filled markers are the attacks chosen by cross-fitted selection, and TGR is never chosen (Table~\ref{tab:attack_side}).
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/04_experiments.tex:336
- İlk atfın cümlesi (paper/manuscript/sections/04_experiments.tex:336):

```latex
It transfers worse than PGD-10 from every one of them, by $-0.218$ to $-0.147$ log units for the scratch-trained ViTs and by $-0.217$ to $-0.168$ for the ImageNet-initialized ones (Figure~\ref{fig:attack_side}).
```

### fig.json v1

- kind = "single" (paper/figures/fig10_attack_side.fig.json:12)
- panels = [1, 1] (paper/figures/fig10_attack_side.fig.json:13)
- naming_step = 1 (paper/figures/fig10_attack_side.fig.json:18)
- naming_kind = "yok" (paper/figures/fig10_attack_side.fig.json:19)
- panel sayısı (panels [satır, sütun] çarpımı): 1 (paper/figures/fig10_attack_side.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig10_attack_side.fig.json)
- figsize_in = [3.35787394492874, 3.7401574803149606] (paper/figures/fig10_attack_side.fig.json:33)
- tuval_mm = [85.29, 95.0] (paper/figures/fig10_attack_side.kanit.json:843)

### fig.json v2

- kind = "single" (paper/figures_v2/fig10_attack_side.fig.json:98)
- panels = [1, 1] (paper/figures_v2/fig10_attack_side.fig.json:141)
- naming_step = 1 (paper/figures_v2/fig10_attack_side.fig.json:94)
- naming_kind = "yok" (paper/figures_v2/fig10_attack_side.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 1 (paper/figures_v2/fig10_attack_side.fig.json:141)
- sayfa boyu: page_mm = [85.302, 92.922] (paper/figures_v2/fig10_attack_side.fig.json:136)

### kanit.json v1

- degerler sayısı: 30 (paper/figures/fig10_attack_side.kanit.json:4)
- benzersiz kaynak sayısı: 1 (paper/figures/fig10_attack_side.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_ayrisim_b5.json | 30 (paper/figures/fig10_attack_side.kanit.json:8) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_ayrisim_b5.json
  - `b5.birincil_C1-R32_V-scr.kaynaklar.ResNet18_AT_s1001.S_tam.pgd` (paper/figures/fig10_attack_side.kanit.json, kaynak satırı 8)
  - `b5.birincil_C1-R32_V-scr.kaynaklar.ResNet18_AT_s1001.S_tam.mi` (paper/figures/fig10_attack_side.kanit.json, kaynak satırı 17)
  - `b5.birincil_C1-R32_V-scr.kaynaklar.ResNet18_AT_s1002.S_tam.pgd` (paper/figures/fig10_attack_side.kanit.json, kaynak satırı 26)

### kanit.json v2

- degerler sayısı: 31 (paper/figures_v2/fig10_attack_side.kanit.json:4)
- benzersiz kaynak sayısı: 3 (paper/figures_v2/fig10_attack_side.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_ayrisim_b5.json | 29 (paper/figures_v2/fig10_attack_side.kanit.json:8) | var | evet |
| results/C1_REFERANS_FOYU.md | 1 (paper/figures_v2/fig10_attack_side.kanit.json:240) | var | evet |
| raporlar/konsey_2026-10-29/hucre_tablosu.json | 1 (paper/figures_v2/fig10_attack_side.kanit.json:249) | var | hayır |

v2 kaynak listesi v1'den farklı:

- yalnız v1'de: yok
- yalnız v2'de: raporlar/konsey_2026-10-29/hucre_tablosu.json, results/C1_REFERANS_FOYU.md

## Şekil 11, fig:gradient_alignment

- Kök dosya adı: fig11_gradient_alignment
- LaTeX ortamı: figure* (paper/manuscript/sections/04_experiments.tex:489)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:491
  `\includegraphics[width=\textwidth]{../figures/fig11_gradient_alignment.pdf}`
- Etiket: fig:gradient_alignment (paper/manuscript/sections/04_experiments.tex:493)
- Altyazı (paper/manuscript/sections/04_experiments.tex:492):

```latex
\textbf{Input-gradient alignment against similarity.} Cosine $c$ between input gradients on clean images against $\log\simt$ for every model pair on CIFAR-10, CIFAR-100 and ImageNetV2; top row, raw; bottom row, residual, with additive model main effects removed from both matrices. Each panel prints the Spearman $r$ and the number of pairs $n$, and every permutation $p$ is at its floor (Table~\ref{tab:mantel}).
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/04_experiments.tex:444
- İlk atfın cümlesi (paper/manuscript/sections/04_experiments.tex:444):

```latex
In every dataset the rank correlation between $c_{ij}$ and $\log\simt_{ij}$ over all model pairs is high, both raw (H10) and after additive model main effects are removed from both matrices (H10k; Table~\ref{tab:mantel}, Figure~\ref{fig:gradient_alignment}): $\rS = 0.943$ and $0.944$ on CIFAR-10 ($20$ models), $0.981$ and $0.912$ on CIFAR-100 ($15$), and $0.694$ and $0.893$ on ImageNetV2 ($14$).
```

### fig.json v1

- kind = "double" (paper/figures/fig11_gradient_alignment.fig.json:12)
- panels = [1, 8] (paper/figures/fig11_gradient_alignment.fig.json:13)
- naming_step = 4 (paper/figures/fig11_gradient_alignment.fig.json:20)
- naming_kind = "serit" (paper/figures/fig11_gradient_alignment.fig.json:21)
- panel sayısı (panels [satır, sütun] çarpımı): 8 (paper/figures/fig11_gradient_alignment.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig11_gradient_alignment.fig.json)
- figsize_in = [6.9893700013837, 4.330708661417323] (paper/figures/fig11_gradient_alignment.fig.json:60)
- tuval_mm = [177.53, 110.0] (paper/figures/fig11_gradient_alignment.kanit.json:1703)

### fig.json v2

- kind = "double" (paper/figures_v2/fig11_gradient_alignment.fig.json:121)
- panels = [1, 6] (paper/figures_v2/fig11_gradient_alignment.fig.json:172)
- naming_step = 4 (paper/figures_v2/fig11_gradient_alignment.fig.json:96)
- naming_kind = "serit" (paper/figures_v2/fig11_gradient_alignment.fig.json:97)
- panel sayısı (panels [satır, sütun] çarpımı): 6 (paper/figures_v2/fig11_gradient_alignment.fig.json:172)
- sayfa boyu: page_mm = [177.588, 90.805] (paper/figures_v2/fig11_gradient_alignment.fig.json:167)

### kanit.json v1

- degerler sayısı: 33 (paper/figures/fig11_gradient_alignment.kanit.json:4)
- benzersiz kaynak sayısı: 3 (paper/figures/fig11_gradient_alignment.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_b10_gradyan/mantel_cifar10.json | 11 (paper/figures/fig11_gradient_alignment.kanit.json:8) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_cifar100.json | 11 (paper/figures/fig11_gradient_alignment.kanit.json:487) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_imagenetv2.json | 11 (paper/figures/fig11_gradient_alignment.kanit.json:796) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_b10_gradyan/mantel_cifar10.json
  - `sinamalar.ham.istatistik` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 8)
  - `sinamalar.ana_etki_artik.istatistik` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 17)
  - `sinamalar.ham.cift_sayisi` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 26)
- results/q1/konsey_b10_gradyan/mantel_cifar100.json
  - `sinamalar.ham.istatistik` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 487)
  - `sinamalar.ana_etki_artik.istatistik` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 496)
  - `sinamalar.ham.cift_sayisi` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 505)
- results/q1/konsey_b10_gradyan/mantel_imagenetv2.json
  - `sinamalar.ham.istatistik` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 796)
  - `sinamalar.ana_etki_artik.istatistik` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 805)
  - `sinamalar.ham.cift_sayisi` (paper/figures/fig11_gradient_alignment.kanit.json, kaynak satırı 814)

### kanit.json v2

- degerler sayısı: 30 (paper/figures_v2/fig11_gradient_alignment.kanit.json:4)
- benzersiz kaynak sayısı: 3 (paper/figures_v2/fig11_gradient_alignment.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_b10_gradyan/mantel_cifar10.json | 10 (paper/figures_v2/fig11_gradient_alignment.kanit.json:8) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_cifar100.json | 10 (paper/figures_v2/fig11_gradient_alignment.kanit.json:852) | var | evet |
| results/q1/konsey_b10_gradyan/mantel_imagenetv2.json | 10 (paper/figures_v2/fig11_gradient_alignment.kanit.json:1356) | var | evet |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 12, fig:estimates_forest

- Kök dosya adı: fig12_estimates_forest
- LaTeX ortamı: figure (paper/manuscript/sections/04_experiments.tex:515)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:517
  `\includegraphics[width=\columnwidth]{../figures/fig12_estimates_forest.pdf}`
- Etiket: fig:estimates_forest (paper/manuscript/sections/04_experiments.tex:519)
- Altyazı (paper/manuscript/sections/04_experiments.tex:518):

```latex
\textbf{Registered estimates on two scales.} Upper card, Contrasts on panel similarity $\sigma$: H1, H2 and descriptive ImageNetV2 rows ($\bar{A}(\sigma, \mathrm{IN}) = \AbarIN$); lower card, Directional terms: K-b and H3 ($A(\rho) = \Arho$). Circles log, diamonds logit, open markers descriptive; thick and thin bars are 90\% and 95\% confidence intervals, over images only on ImageNetV2. The $\pm0.10$ band applies to log rows only.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/04_experiments.tex:503
- İlk atfın cümlesi (paper/manuscript/sections/04_experiments.tex:503):

```latex
The symmetric findings do not depend on the scale on which rates are compared (Figure~\ref{fig:estimates_forest}).
```

### fig.json v1

- kind = "single" (paper/figures/fig12_estimates_forest.fig.json:12)
- panels = [1, 3] (paper/figures/fig12_estimates_forest.fig.json:13)
- naming_step = 4 (paper/figures/fig12_estimates_forest.fig.json:20)
- naming_kind = "renk" (paper/figures/fig12_estimates_forest.fig.json:21)
- panel sayısı (panels [satır, sütun] çarpımı): 3 (paper/figures/fig12_estimates_forest.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig12_estimates_forest.fig.json)
- figsize_in = [3.35787394492874, 5.0] (paper/figures/fig12_estimates_forest.fig.json:54)
- tuval_mm = [85.29, 127.0] (paper/figures/fig12_estimates_forest.kanit.json:1715)

### fig.json v2

- kind = "single" (paper/figures_v2/fig12_estimates_forest.fig.json:107)
- panels = [1, 2] (paper/figures_v2/fig12_estimates_forest.fig.json:149)
- naming_step = 4 (paper/figures_v2/fig12_estimates_forest.fig.json:94)
- naming_kind = "serit" (paper/figures_v2/fig12_estimates_forest.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 2 (paper/figures_v2/fig12_estimates_forest.fig.json:149)
- sayfa boyu: page_mm = [85.302, 115.993] (paper/figures_v2/fig12_estimates_forest.fig.json:144)

### kanit.json v1

- degerler sayısı: 72 (paper/figures/fig12_estimates_forest.kanit.json:4)
- benzersiz kaynak sayısı: 4 (paper/figures/fig12_estimates_forest.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_ayrisim_b4.json | 31 (paper/figures/fig12_estimates_forest.kanit.json:8) | var | evet |
| results/q1/konsey_b8_imagenetv2/b8_betimsel.json | 21 (paper/figures/fig12_estimates_forest.kanit.json:98) | var | evet |
| results/q1/konsey_ayrisim_b2.json | 10 (paper/figures/fig12_estimates_forest.kanit.json:368) | var | evet |
| results/q1/konsey_b9_c100/b9_dondurulmus_b2.json | 10 (paper/figures/fig12_estimates_forest.kanit.json:413) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/konsey_ayrisim_b4.json
  - `b4.F_B4.karsitliklar.H1.kestirim` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 8)
  - `b4.F_B4.karsitliklar.H1.ci90[0]` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 17)
  - `b4.F_B4.karsitliklar.H1.ci90[1]` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 26)
- results/q1/konsey_b8_imagenetv2/b8_betimsel.json
  - `ciftler[0].A_sigma` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 98)
  - `ciftler[0].goruntu_bootstrap_ci90[0]` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 107)
  - `ciftler[0].goruntu_bootstrap_ci90[1]` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 116)
- results/q1/konsey_ayrisim_b2.json
  - `b2.F_B2.K-b.ort` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 368)
  - `b2.F_B2.K-b.ci90[0]` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 377)
  - `b2.F_B2.K-b.ci90[1]` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 386)
- results/q1/konsey_b9_c100/b9_dondurulmus_b2.json
  - `b2.F_B2.K-b.ort` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 413)
  - `b2.F_B2.K-b.ci90[0]` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 422)
  - `b2.F_B2.K-b.ci90[1]` (paper/figures/fig12_estimates_forest.kanit.json, kaynak satırı 431)

### kanit.json v2

- degerler sayısı: 72 (paper/figures_v2/fig12_estimates_forest.kanit.json:4)
- benzersiz kaynak sayısı: 4 (paper/figures_v2/fig12_estimates_forest.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/konsey_ayrisim_b4.json | 31 (paper/figures_v2/fig12_estimates_forest.kanit.json:8) | var | evet |
| results/q1/konsey_b8_imagenetv2/b8_betimsel.json | 21 (paper/figures_v2/fig12_estimates_forest.kanit.json:88) | var | evet |
| results/q1/konsey_ayrisim_b2.json | 10 (paper/figures_v2/fig12_estimates_forest.kanit.json:328) | var | evet |
| results/q1/konsey_b9_c100/b9_dondurulmus_b2.json | 10 (paper/figures_v2/fig12_estimates_forest.kanit.json:368) | var | evet |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 13, fig:protocol_settings

- Kök dosya adı: fig13_protocol_settings
- LaTeX ortamı: figure (paper/manuscript/sections/04_experiments.tex:554)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:556
  `\includegraphics[width=\columnwidth]{../figures/fig13_protocol_settings.pdf}`
- Etiket: fig:protocol_settings (paper/manuscript/sections/04_experiments.tex:558)
- Altyazı (paper/manuscript/sections/04_experiments.tex:557):

```latex
\textbf{Protocol by setting.} Transfer asymmetry (CNN$\rightarrow$ViT minus ViT$\rightarrow$CNN, points) of the ResNet-18 and ViT-Tiny pair under the four conditioning protocols (PGD-10, full test sets), mean$\pm$SD over three seed pairs with the pairs as small markers; SVHN has two pairs and no mean. The spread column is the per-pair range over the four protocols, averaged over pairs.
```

- \ref atıfları (altyazı dışı, 2 geçiş): paper/manuscript/sections/04_experiments.tex:529, paper/manuscript/sections/04_experiments.tex:529
- İlk atfın cümlesi (paper/manuscript/sections/04_experiments.tex:529):

```latex
Because outcomes are logged per image, the same attack runs can be scored under every protocol of Figure~\ref{fig:protocol_sets}, and on the pair the choice alone moves the asymmetry from $+4.36\pm0.44$ points under target-correct to $+19.37\pm1.27$ under successful-source, a mean per-pair spread of $15.01\pm0.84$ points (Figures~\ref{fig:protocol_settings} and~\ref{fig:protocol_sets}).
```

### fig.json v1

- kind = "single" (paper/figures/fig13_protocol_settings.fig.json:12)
- panels = [1, 1] (paper/figures/fig13_protocol_settings.fig.json:13)
- naming_step = 1 (paper/figures/fig13_protocol_settings.fig.json:18)
- naming_kind = "yok" (paper/figures/fig13_protocol_settings.fig.json:19)
- panel sayısı (panels [satır, sütun] çarpımı): 1 (paper/figures/fig13_protocol_settings.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig13_protocol_settings.fig.json)
- figsize_in = [3.35787394492874, 3.3070866141732287] (paper/figures/fig13_protocol_settings.fig.json:33)
- tuval_mm = [85.29, 84.0] (paper/figures/fig13_protocol_settings.kanit.json:1639)

### fig.json v2

- kind = "single" (paper/figures_v2/fig13_protocol_settings.fig.json:115)
- panels = [1, 4] (paper/figures_v2/fig13_protocol_settings.fig.json:179)
- naming_step = 3 (paper/figures_v2/fig13_protocol_settings.fig.json:94)
- naming_kind = "rakam" (paper/figures_v2/fig13_protocol_settings.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 4 (paper/figures_v2/fig13_protocol_settings.fig.json:179)
- sayfa boyu: page_mm = [85.302, 112.183] (paper/figures_v2/fig13_protocol_settings.fig.json:174)

### kanit.json v1

- degerler sayısı: 79 (paper/figures/fig13_protocol_settings.kanit.json:4)
- benzersiz kaynak sayısı: 4 (paper/figures/fig13_protocol_settings.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/c1_transfer/c1_transfer_summary.json | 23 (paper/figures/fig13_protocol_settings.kanit.json:8) | var | evet |
| results/q1/cifar100/transfer/e1_transfer_summary.json | 23 (paper/figures/fig13_protocol_settings.kanit.json:215) | var | evet |
| results/q1/svhn/transfer/e7_transfer_summary.json | 10 (paper/figures/fig13_protocol_settings.kanit.json:422) | var | evet |
| results/q1/cifar10_l2/transfer/e6_l2_transfer_summary.json | 23 (paper/figures/fig13_protocol_settings.kanit.json:512) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/c1_transfer/c1_transfer_summary.json
  - `protocols.raw.diff.values[0]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 8)
  - `protocols.raw.diff.values[1]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 17)
  - `protocols.raw.diff.values[2]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 26)
- results/q1/cifar100/transfer/e1_transfer_summary.json
  - `protocols.raw.diff.values[0]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 215)
  - `protocols.raw.diff.values[1]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 224)
  - `protocols.raw.diff.values[2]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 233)
- results/q1/svhn/transfer/e7_transfer_summary.json
  - `protocols.raw.diff.values[0]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 422)
  - `protocols.raw.diff.values[1]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 431)
  - `protocols.target_correct.diff.values[0]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 440)
- results/q1/cifar10_l2/transfer/e6_l2_transfer_summary.json
  - `protocols.raw.diff.values[0]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 512)
  - `protocols.raw.diff.values[1]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 521)
  - `protocols.raw.diff.values[2]` (paper/figures/fig13_protocol_settings.kanit.json, kaynak satırı 530)

### kanit.json v2

- degerler sayısı: 79 (paper/figures_v2/fig13_protocol_settings.kanit.json:4)
- benzersiz kaynak sayısı: 4 (paper/figures_v2/fig13_protocol_settings.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/c1_transfer/c1_transfer_summary.json | 23 (paper/figures_v2/fig13_protocol_settings.kanit.json:8) | var | evet |
| results/q1/cifar100/transfer/e1_transfer_summary.json | 23 (paper/figures_v2/fig13_protocol_settings.kanit.json:32) | var | evet |
| results/q1/svhn/transfer/e7_transfer_summary.json | 10 (paper/figures_v2/fig13_protocol_settings.kanit.json:56) | var | evet |
| results/q1/cifar10_l2/transfer/e6_l2_transfer_summary.json | 23 (paper/figures_v2/fig13_protocol_settings.kanit.json:72) | var | evet |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 14, fig:protocol_sets

- Kök dosya adı: fig14_protocol_sets
- LaTeX ortamı: figure (paper/manuscript/sections/04_experiments.tex:564)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:566
  `\includegraphics[width=\columnwidth]{../figures/fig14_protocol_sets.pdf}`
- Etiket: fig:protocol_sets (paper/manuscript/sections/04_experiments.tex:568)
- Altyazı (paper/manuscript/sections/04_experiments.tex:567):

```latex
\textbf{Conditioning sets and measured asymmetry.} Conditioning sets: nested evaluation sets in the CNN$\rightarrow$ViT direction (schematic, not area-proportional) with masks and $N$ averaged over seed pairs. Measured asymmetry: mean$\pm$SD of the within-pair difference, pairs as open markers; steps are the identity term of Equation~\eqref{eq:raw_identity}, the marginal subsets both-correct removes and the source robustness successful-source selects on.
```

- \ref atıfları (altyazı dışı, 3 geçiş): paper/manuscript/sections/03_methodology.tex:215, paper/manuscript/sections/04_experiments.tex:529, paper/manuscript/sections/04_experiments.tex:529
- İlk atfın cümlesi (paper/manuscript/sections/03_methodology.tex:215):

```latex
Conditioning on correctly classified images is established practice (Section~\ref{subsec:rw_protocols}), yet the conditioning set is a protocol choice, and the protocol layer of Section~\ref{subsec:transfer} scores three alternatives on the same per-sample records, with masks drawn there in the top card of Figure~\ref{fig:protocol_sets}: the unconditioned rate, the \emph{both-correct} rate~\cite{mahmood2021robustness, ravikumar2023trend} and the \emph{successful-source} rate of Ravikumar et al.~\cite{ravikumar2023trend}, read strictly so that white-box success presupposes a clean-correct source; a loose reading without that condition is a sensitivity analysis only.
```

### fig.json v1

- kind = "single" (paper/figures/fig14_protocol_sets.fig.json:12)
- panels = [1, 2] (paper/figures/fig14_protocol_sets.fig.json:13)
- naming_step = 4 (paper/figures/fig14_protocol_sets.fig.json:20)
- naming_kind = "serit" (paper/figures/fig14_protocol_sets.fig.json:21)
- panel sayısı (panels [satır, sütun] çarpımı): 2 (paper/figures/fig14_protocol_sets.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig14_protocol_sets.fig.json)
- figsize_in = [3.35787394492874, 4.645669291338583] (paper/figures/fig14_protocol_sets.fig.json:53)
- tuval_mm = [85.29, 118.0] (paper/figures/fig14_protocol_sets.kanit.json:832)

### fig.json v2

- kind = "single" (paper/figures_v2/fig14_protocol_sets.fig.json:351)
- panels = [1, 2] (paper/figures_v2/fig14_protocol_sets.fig.json:451)
- naming_step = 4 (paper/figures_v2/fig14_protocol_sets.fig.json:103)
- naming_kind = "serit" (paper/figures_v2/fig14_protocol_sets.fig.json:104)
- panel sayısı (panels [satır, sütun] çarpımı): 2 (paper/figures_v2/fig14_protocol_sets.fig.json:451)
- sayfa boyu: page_mm = [85.302, 126.577] (paper/figures_v2/fig14_protocol_sets.fig.json:446)

### kanit.json v1

- degerler sayısı: 39 (paper/figures/fig14_protocol_sets.kanit.json:4)
- benzersiz kaynak sayısı: 2 (paper/figures/fig14_protocol_sets.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/fig_protokol_kumeleri_veri.json | 31 (paper/figures/fig14_protocol_sets.kanit.json:8) | var | evet |
| results/c1_transfer/c1_transfer_summary.json | 8 (paper/figures/fig14_protocol_sets.kanit.json:260) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/fig_protokol_kumeleri_veri.json
  - `protokoller.raw.asimetri_ort` (paper/figures/fig14_protocol_sets.kanit.json, kaynak satırı 8)
  - `protokoller.raw.asimetri_sd` (paper/figures/fig14_protocol_sets.kanit.json, kaynak satırı 17)
  - `protokoller.raw.n_CNN_to_ViT` (paper/figures/fig14_protocol_sets.kanit.json, kaynak satırı 26)
- results/c1_transfer/c1_transfer_summary.json
  - `protocols.raw.n_cond_CNN_to_ViT.mean` (paper/figures/fig14_protocol_sets.kanit.json, kaynak satırı 260)
  - `protocols.raw.n_cond_ViT_to_CNN.mean` (paper/figures/fig14_protocol_sets.kanit.json, kaynak satırı 269)
  - `protocols.target_correct.n_cond_CNN_to_ViT.mean` (paper/figures/fig14_protocol_sets.kanit.json, kaynak satırı 278)

### kanit.json v2

- degerler sayısı: 31 (paper/figures_v2/fig14_protocol_sets.kanit.json:4)
- benzersiz kaynak sayısı: 1 (paper/figures_v2/fig14_protocol_sets.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/fig_protokol_kumeleri_veri.json | 31 (paper/figures_v2/fig14_protocol_sets.kanit.json:8) | var | evet |

v2 kaynak listesi v1'den farklı:

- yalnız v1'de: results/c1_transfer/c1_transfer_summary.json
- yalnız v2'de: yok

## Şekil 15, fig:spread_clean_gap

- Kök dosya adı: fig15_spread_clean_gap
- LaTeX ortamı: figure (paper/manuscript/sections/04_experiments.tex:574)
- \includegraphics: paper/manuscript/sections/04_experiments.tex:576
  `\includegraphics[width=\columnwidth]{../figures/fig15_spread_clean_gap.pdf}`
- Etiket: fig:spread_clean_gap (paper/manuscript/sections/04_experiments.tex:578)
- Altyazı (paper/manuscript/sections/04_experiments.tex:577):

```latex
\textbf{Protocol spread against the clean-accuracy gap.} All $60$ model pairs. Three-protocol spread (top): unconditioned, target-correct and both-correct, open rings for the identity prediction of Equation~\eqref{eq:raw_identity} at $p = 1$; Successful-source minus both-correct (bottom): the term the top card leaves out. Markers separate settings, last-checkpoint and standard-trained pairs and the RobustBench pool; no line is fitted, as pairs share models.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/04_experiments.tex:547
- İlk atfın cümlesi (paper/manuscript/sections/04_experiments.tex:547):

```latex
Figure~\ref{fig:spread_clean_gap} places every measured pair on the clean-accuracy gap.
```

### fig.json v1

- kind = "single" (paper/figures/fig15_spread_clean_gap.fig.json:12)
- panels = [1, 3] (paper/figures/fig15_spread_clean_gap.fig.json:13)
- naming_step = 4 (paper/figures/fig15_spread_clean_gap.fig.json:20)
- naming_kind = "serit" (paper/figures/fig15_spread_clean_gap.fig.json:21)
- panel sayısı (panels [satır, sütun] çarpımı): 3 (paper/figures/fig15_spread_clean_gap.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig15_spread_clean_gap.fig.json)
- figsize_in = [3.35787394492874, 4.685039370078741] (paper/figures/fig15_spread_clean_gap.fig.json:54)
- tuval_mm = [85.29, 119.0] (paper/figures/fig15_spread_clean_gap.kanit.json:2537)

### fig.json v2

- kind = "single" (paper/figures_v2/fig15_spread_clean_gap.fig.json:107)
- panels = [1, 2] (paper/figures_v2/fig15_spread_clean_gap.fig.json:146)
- naming_step = 4 (paper/figures_v2/fig15_spread_clean_gap.fig.json:94)
- naming_kind = "serit" (paper/figures_v2/fig15_spread_clean_gap.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 2 (paper/figures_v2/fig15_spread_clean_gap.fig.json:146)
- sayfa boyu: page_mm = [85.302, 107.315] (paper/figures_v2/fig15_spread_clean_gap.fig.json:141)

### kanit.json v1

- degerler sayısı: 240 (paper/figures/fig15_spread_clean_gap.kanit.json:4)
- benzersiz kaynak sayısı: 1 (paper/figures/fig15_spread_clean_gap.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/fig_yayilim_temiz_fark_veri.json | 240 (paper/figures/fig15_spread_clean_gap.kanit.json:8) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/q1/fig_yayilim_temiz_fark_veri.json
  - `noktalar[0].temiz_fark_mutlak` (paper/figures/fig15_spread_clean_gap.kanit.json, kaynak satırı 8)
  - `noktalar[0].yayilim_uc` (paper/figures/fig15_spread_clean_gap.kanit.json, kaynak satırı 16)
  - `noktalar[0].bas_kaynak_eksi_bc_asimetri` (paper/figures/fig15_spread_clean_gap.kanit.json, kaynak satırı 24)

### kanit.json v2

- degerler sayısı: 249 (paper/figures_v2/fig15_spread_clean_gap.kanit.json:4)
- benzersiz kaynak sayısı: 1 (paper/figures_v2/fig15_spread_clean_gap.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/q1/fig_yayilim_temiz_fark_veri.json | 249 (paper/figures_v2/fig15_spread_clean_gap.kanit.json:8) | var | evet |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

## Şekil 16, fig:epsilon_sweep

- Kök dosya adı: fig16_epsilon_sweep
- LaTeX ortamı: figure (paper/manuscript/sections/07_appendix.tex:30)
- \includegraphics: paper/manuscript/sections/07_appendix.tex:32
  `\includegraphics[width=\columnwidth]{../figures/fig16_epsilon_sweep.pdf}`
- Etiket: fig:epsilon_sweep (paper/manuscript/sections/07_appendix.tex:34)
- Altyazı (paper/manuscript/sections/07_appendix.tex:33):

```latex
\textbf{Robust accuracy under PGD-10.} Accuracy against the budget $\eps$ on the CIFAR-10 test set, mean$\pm$SD over three seed pairs with bars narrower than the markers; clean is $\eps = 0$, and WRN-28-10 is a single robust RobustBench model. This separate evaluation differs from Table~\ref{tab:main_results} by at most $0.08$ points at $8/255$.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/07_appendix.tex:27
- İlk atfın cümlesi (paper/manuscript/sections/07_appendix.tex:27):

```latex
The CNN's margin over the ViT is widest at small perturbation budgets ($77.30$ against $64.10\%$ at $2/255$) and narrows at $16/255$ ($20.38$ against $12.16\%$; Figure~\ref{fig:epsilon_sweep}).
```

### fig.json v1

- kind = "single" (paper/figures/fig16_epsilon_sweep.fig.json:12)
- panels = [1, 1] (paper/figures/fig16_epsilon_sweep.fig.json:13)
- naming_step = 1 (paper/figures/fig16_epsilon_sweep.fig.json:18)
- naming_kind = "yok" (paper/figures/fig16_epsilon_sweep.fig.json:19)
- panel sayısı (panels [satır, sütun] çarpımı): 1 (paper/figures/fig16_epsilon_sweep.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig16_epsilon_sweep.fig.json)
- figsize_in = [3.35787394492874, 2.440944881889764] (paper/figures/fig16_epsilon_sweep.fig.json:33)
- tuval_mm = [85.29, 62.0] (paper/figures/fig16_epsilon_sweep.kanit.json:919)

### fig.json v2

- kind = "single" (paper/figures_v2/fig16_epsilon_sweep.fig.json:98)
- panels = [1, 1] (paper/figures_v2/fig16_epsilon_sweep.fig.json:141)
- naming_step = 1 (paper/figures_v2/fig16_epsilon_sweep.fig.json:94)
- naming_kind = "yok" (paper/figures_v2/fig16_epsilon_sweep.fig.json:95)
- panel sayısı (panels [satır, sütun] çarpımı): 1 (paper/figures_v2/fig16_epsilon_sweep.fig.json:141)
- sayfa boyu: page_mm = [85.302, 102.023] (paper/figures_v2/fig16_epsilon_sweep.fig.json:136)

### kanit.json v1

- degerler sayısı: 55 (paper/figures/fig16_epsilon_sweep.kanit.json:4)
- benzersiz kaynak sayısı: 7 (paper/figures/fig16_epsilon_sweep.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/wrn_eval/wrn_eval_summary.json | 5 (paper/figures/fig16_epsilon_sweep.kanit.json:8) | var | hayır |
| results/c1_sweep/pair1/resnet18/resnet18_robustness_results.csv | 15 (paper/figures/fig16_epsilon_sweep.kanit.json:53) | var | evet |
| results/c1_sweep/pair2/resnet18/resnet18_robustness_results.csv | 5 (paper/figures/fig16_epsilon_sweep.kanit.json:61) | var | evet |
| results/c1_sweep/pair3/resnet18/resnet18_robustness_results.csv | 5 (paper/figures/fig16_epsilon_sweep.kanit.json:69) | var | evet |
| results/c1_sweep/pair1/vit_tiny/vit_tiny_robustness_results.csv | 15 (paper/figures/fig16_epsilon_sweep.kanit.json:263) | var | evet |
| results/c1_sweep/pair2/vit_tiny/vit_tiny_robustness_results.csv | 5 (paper/figures/fig16_epsilon_sweep.kanit.json:271) | var | evet |
| results/c1_sweep/pair3/vit_tiny/vit_tiny_robustness_results.csv | 5 (paper/figures/fig16_epsilon_sweep.kanit.json:279) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/wrn_eval/wrn_eval_summary.json
  - `results.clean.accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 8)
  - `results.pgd10_eps0.00784.accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 17)
  - `results.pgd10_eps0.01569.accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 26)
- results/c1_sweep/pair1/resnet18/resnet18_robustness_results.csv
  - `row Attack=clean, Epsilon=0.0.Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 53)
  - `Accuracy over the three pairs` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 77)
  - `row Attack=pgd, Epsilon=eps_sweep[0].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 95)
- results/c1_sweep/pair2/resnet18/resnet18_robustness_results.csv
  - `row Attack=clean, Epsilon=0.0.Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 61)
  - `row Attack=pgd, Epsilon=eps_sweep[0].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 103)
  - `row Attack=pgd, Epsilon=eps_sweep[1].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 145)
- results/c1_sweep/pair3/resnet18/resnet18_robustness_results.csv
  - `row Attack=clean, Epsilon=0.0.Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 69)
  - `row Attack=pgd, Epsilon=eps_sweep[0].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 111)
  - `row Attack=pgd, Epsilon=eps_sweep[1].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 153)
- results/c1_sweep/pair1/vit_tiny/vit_tiny_robustness_results.csv
  - `row Attack=clean, Epsilon=0.0.Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 263)
  - `Accuracy over the three pairs` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 287)
  - `row Attack=pgd, Epsilon=eps_sweep[0].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 305)
- results/c1_sweep/pair2/vit_tiny/vit_tiny_robustness_results.csv
  - `row Attack=clean, Epsilon=0.0.Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 271)
  - `row Attack=pgd, Epsilon=eps_sweep[0].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 313)
  - `row Attack=pgd, Epsilon=eps_sweep[1].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 355)
- results/c1_sweep/pair3/vit_tiny/vit_tiny_robustness_results.csv
  - `row Attack=clean, Epsilon=0.0.Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 279)
  - `row Attack=pgd, Epsilon=eps_sweep[0].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 321)
  - `row Attack=pgd, Epsilon=eps_sweep[1].Accuracy` (paper/figures/fig16_epsilon_sweep.kanit.json, kaynak satırı 363)

### kanit.json v2

- degerler sayısı: 26 (paper/figures_v2/fig16_epsilon_sweep.kanit.json:4)
- benzersiz kaynak sayısı: 4 (paper/figures_v2/fig16_epsilon_sweep.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/c1_sweep/pair1/vit_tiny/vit_tiny_robustness_results.csv | 10 (paper/figures_v2/fig16_epsilon_sweep.kanit.json:8) | var | evet |
| results/c1_sweep/pair1/resnet18/resnet18_robustness_results.csv | 10 (paper/figures_v2/fig16_epsilon_sweep.kanit.json:88) | var | evet |
| results/wrn_eval/wrn_eval_summary.json | 5 (paper/figures_v2/fig16_epsilon_sweep.kanit.json:168) | var | hayır |
| results/C1_REFERANS_FOYU.md | 1 (paper/figures_v2/fig16_epsilon_sweep.kanit.json:208) | var | evet |

v2 kaynak listesi v1'den farklı:

- yalnız v1'de: results/c1_sweep/pair2/resnet18/resnet18_robustness_results.csv, results/c1_sweep/pair2/vit_tiny/vit_tiny_robustness_results.csv, results/c1_sweep/pair3/resnet18/resnet18_robustness_results.csv, results/c1_sweep/pair3/vit_tiny/vit_tiny_robustness_results.csv
- yalnız v2'de: results/C1_REFERANS_FOYU.md

## Şekil 17, fig:feature_degradation

- Kök dosya adı: fig17_feature_degradation
- LaTeX ortamı: figure (paper/manuscript/sections/07_appendix.tex:87)
- \includegraphics: paper/manuscript/sections/07_appendix.tex:89
  `\includegraphics[width=\columnwidth]{../figures/fig17_feature_degradation.pdf}`
- Etiket: fig:feature_degradation (paper/manuscript/sections/07_appendix.tex:91)
- Altyazı (paper/manuscript/sections/07_appendix.tex:90):

```latex
\textbf{Feature degradation of ViT-Tiny under attack.} Per layer over three runs: CLS attention entropy change, with 90\% intervals of the run-level TOST inside the shaded $\pm0.05$-nat margin (top); CLS attention displacement (TV) (middle); Block-output cosine under attack for the CLS token, the patch-token mean and all tokens (bottom), both mean$\pm$SD. The ViT is attacked with its own PGD-10.
```

- \ref atıfları (altyazı dışı, 1 geçiş): paper/manuscript/sections/07_appendix.tex:84
- İlk atfın cümlesi (paper/manuscript/sections/07_appendix.tex:84):

```latex
The entropy of the head-averaged CLS attention does not change: the largest per-layer change is $0.0045$ nats against clean values of $4.61$ to $5.11$, and run-level TOST at $\pm0.05$ nats accepts equivalence in all $12$ layers (top card of Figure~\ref{fig:feature_degradation}).
```

### fig.json v1

- kind = "single" (paper/figures/fig17_feature_degradation.fig.json:12)
- panels = [1, 4] (paper/figures/fig17_feature_degradation.fig.json:13)
- naming_step = 4 (paper/figures/fig17_feature_degradation.fig.json:20)
- naming_kind = "serit" (paper/figures/fig17_feature_degradation.fig.json:21)
- panel sayısı (panels [satır, sütun] çarpımı): 4 (paper/figures/fig17_feature_degradation.fig.json:13)
- sayfa boyu: page_mm: bulunamadı (paper/figures/fig17_feature_degradation.fig.json)
- figsize_in = [3.35787394492874, 4.7637795275590555] (paper/figures/fig17_feature_degradation.fig.json:62)
- tuval_mm = [85.29, 121.0] (paper/figures/fig17_feature_degradation.kanit.json:4067)

### fig.json v2

- kind = "single" (paper/figures_v2/fig17_feature_degradation.fig.json:820)
- panels = [1, 3] (paper/figures_v2/fig17_feature_degradation.fig.json:897)
- naming_step = 2 (paper/figures_v2/fig17_feature_degradation.fig.json:103)
- naming_kind = "akis" (paper/figures_v2/fig17_feature_degradation.fig.json:104)
- panel sayısı (panels [satır, sütun] çarpımı): 3 (paper/figures_v2/fig17_feature_degradation.fig.json:897)
- sayfa boyu: page_mm = [85.302, 92.922] (paper/figures_v2/fig17_feature_degradation.fig.json:892)

### kanit.json v1

- degerler sayısı: 205 (paper/figures/fig17_feature_degradation.kanit.json:4)
- benzersiz kaynak sayısı: 4 (paper/figures/fig17_feature_degradation.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/c1_c4/pair1/c4_summary.json | 144 (paper/figures/fig17_feature_degradation.kanit.json:8) | var | evet |
| results/c1_c4/pair2/c4_summary.json | 24 (paper/figures/fig17_feature_degradation.kanit.json:16) | var | evet |
| results/c1_c4/pair3/c4_summary.json | 24 (paper/figures/fig17_feature_degradation.kanit.json:24) | var | evet |
| results/c1_c4/c4_entropy_tost.json | 13 (paper/figures/fig17_feature_degradation.kanit.json:95) | var | evet |

Örnek anahtar_yolu (kaynak başına en fazla 3 farklı):

- results/c1_c4/pair1/c4_summary.json
  - `vit.attention.entropy_delta_mean[0]` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 8)
  - `vit.attention.entropy_delta_mean[0] (pairs 1-3)` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 32)
  - `vit.attention.displacement_mean[0]` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 50)
- results/c1_c4/pair2/c4_summary.json
  - `vit.attention.entropy_delta_mean[0]` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 16)
  - `vit.attention.displacement_mean[0]` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 58)
  - `vit.attention.entropy_delta_mean[1]` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 165)
- results/c1_c4/pair3/c4_summary.json
  - `vit.attention.entropy_delta_mean[0]` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 24)
  - `vit.attention.displacement_mean[0]` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 66)
  - `vit.attention.entropy_delta_mean[1]` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 173)
- results/c1_c4/c4_entropy_tost.json
  - `entropi_TOST.katmanlar[0].GA90` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 95)
  - `entropi_TOST.katmanlar[1].GA90` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 244)
  - `entropi_TOST.katmanlar[2].GA90` (paper/figures/fig17_feature_degradation.kanit.json, kaynak satırı 393)

### kanit.json v2

- degerler sayısı: 169 (paper/figures_v2/fig17_feature_degradation.kanit.json:4)
- benzersiz kaynak sayısı: 4 (paper/figures_v2/fig17_feature_degradation.kanit.json:4)

| kaynak | değer adedi (ilk kaynak satırı) | diskte | izinli yol öneki |
|---|---|---|---|
| results/c1_c4/pair1/c4_summary.json | 120 (paper/figures_v2/fig17_feature_degradation.kanit.json:8) | var | evet |
| results/c1_c4/pair2/c4_summary.json | 12 (paper/figures_v2/fig17_feature_degradation.kanit.json:24) | var | evet |
| results/c1_c4/pair3/c4_summary.json | 12 (paper/figures_v2/fig17_feature_degradation.kanit.json:32) | var | evet |
| results/c1_c4/c4_entropy_tost.json | 25 (paper/figures_v2/fig17_feature_degradation.kanit.json:40) | var | evet |

v2 kaynak listesi v1 ile aynı (dosya kümesi olarak).

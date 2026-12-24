<!-- scoring: ayarli -->
# Figure QC report

Generated 2026-12-24T17:56:24+00:00; verdict from the ayarli scoring; both scorings are shown, 90 is the line.

| Figure | Adjusted | Strict | Strict ceiling | Verdict | Strict verdict | Blocking | Warnings |
|---|---:|---:|---|---|---|---|---:|
| fig7_source_gap_split | 94.0 | 94.0 | 100/100 = 100.0 (90 = 90) | PASS | PASS | - | 0 |

## fig7_source_gap_split -- ayarli: 94.0/100 PASS (ceiling 100/100 = 100.0)

| Check | Pts | Status | Detail |
|---|---:|---|---|
| A1 Placed scale within 2% of 1.000 | 6/6 | PASS | kind double: canvas 503.23pt, venue 503.23pt, scale 1.0000 |
| A2 Minimum rendered type >= 8pt | 8/8 | PASS | smallest 8.00pt on '0.0 0.1 0.2 0.3 0.4 0.5' |
| A3 All sizes on the derived 3-step scale | 4/4 | PASS | sizes [8.0, 9.0] [style H sizes [8.0, 8.4, 9.0]] |
| A4 Height within the float budget (no tolerance) | 4/4 | PASS | 2.520in vs budget 6.509in |
| A5 No dead margin band over 6% | 4/4 | PASS | margins balanced |
| A6 Panel frames aligned | 4/4 | PASS | left edges [1.4, 169.6, 337.9], bottom edges [157.3] |
| B1 Every colour bound in the palette | 5/5 | PASS | 8 colours, all bound |
| B2 CVD separation, or redundant channels | 5/5 | PASS | worst CVD dE 19.6 (mitigated by marker/linestyle/hatch) |
| B3 Greyscale separation, or redundant channels | 4/4 | PASS | worst dL* 23.1 |
| B4 Every series has a non-colour channel | 3/3 | PASS | all series redundant |
| B5 Low-contrast series carry direct labels | 3/3 | PASS | ok |
| C1 Fonts embedded, zero Type 3 | 6/6 | PASS | 2 fonts, all embedded |
| C2 All four formats, PNG above the dpi floor | 4/4 | PASS | have ['pdf', 'eps', 'svg', 'png'], PNG 600dpi |
| C3 Manuscript includes the vector asset | 4/4 | PASS | includes ../figures_v3/fig7_source_gap_split.pdf |
| C4 Filename matches rendered figure number | 0/3 | WARN | fig7_source_gap_split: a main-text figure name ends in _visio or _chart |
| C5 Manifest present, no AI render, no icon fonts | 3/3 | PASS | provenance=computed |
| D1 No dual axis | 4/4 | PASS | built with figspec, which blocks twinx |
| D2 Axis conventions | 3/3 | PASS | enforced by figspec at draw time |
| D3 Error-bar semantics declared | 3/3 | PASS | no error bars drawn |
| D4 No text-on-text collisions | 2/5 | WARN | 3 overlapping text boxes |
| D5 No internal experiment codes in the artwork | 3/3 | PASS | clean |
| D6 Sample size stated per panel, or exempt with a reason | 2/2 | PASS | 3 'n = ...' annotations for 3 of 4 panels; exempt:  (key to the marks above) |
| E1 Caption within the venue's word limit, with a bold lead-in | 4/4 | PASS | 60 words, 0 in mandatory sentences, 60 counted; limit 60 on ieee_access; lead-in yes |
| E2 Manifest states the figure's one-sentence message | 3/3 | PASS | Most of ViT-Tiny's source gap is symmetric on both CIFAR sets.... |
| E3 Structural comparison against the liked reference and the catalogue | 3/3 | PASS | 6/6 richness items pass; distance to the liked reference 0.002 (0/5 on the disliked side); catalogue 0.237 |

## fig7_source_gap_split -- kati: 94.0/100 PASS (ceiling 100/100 = 100.0)

| Check | Pts | Status | Detail |
|---|---:|---|---|
| A1 Placed scale within 2% of 1.000 | 6/6 | PASS | kind double: canvas 503.23pt, venue 503.23pt, scale 1.0000 |
| A2 Minimum rendered type >= 8pt | 8/8 | PASS | smallest 8.00pt on '0.0 0.1 0.2 0.3 0.4 0.5' |
| A3 All sizes on the derived 3-step scale | 4/4 | PASS | sizes [8.0, 9.0] |
| A4 Height within the float budget (no tolerance) | 4/4 | PASS | 2.520in vs budget 6.509in |
| A5 No dead margin band over 6% | 4/4 | PASS | margins balanced |
| A6 Panel frames aligned | 4/4 | PASS | left edges [1.4, 169.6, 337.9], bottom edges [157.3] |
| B1 Every colour bound in the palette | 5/5 | PASS | 8 colours, all bound |
| B2 CVD separation, or redundant channels | 5/5 | PASS | worst CVD dE 19.6 (mitigated by marker/linestyle/hatch) |
| B3 Greyscale separation, or redundant channels | 4/4 | PASS | worst dL* 23.1 |
| B4 Every series has a non-colour channel | 3/3 | PASS | all series redundant |
| B5 Low-contrast series carry direct labels | 3/3 | PASS | ok |
| C1 Fonts embedded, zero Type 3 | 6/6 | PASS | 2 fonts, all embedded |
| C2 All four formats, PNG above the dpi floor | 4/4 | PASS | have ['pdf', 'eps', 'svg', 'png'], PNG 600dpi |
| C3 Manuscript includes the vector asset | 4/4 | PASS | includes ../figures_v3/fig7_source_gap_split.pdf |
| C4 Filename matches rendered figure number | 0/3 | WARN | fig7_source_gap_split: a main-text figure name ends in _visio or _chart |
| C5 Manifest present, no AI render, no icon fonts | 3/3 | PASS | provenance=computed |
| D1 No dual axis | 4/4 | PASS | built with figspec, which blocks twinx |
| D2 Axis conventions | 3/3 | PASS | enforced by figspec at draw time |
| D3 Error-bar semantics declared | 3/3 | PASS | no error bars drawn |
| D4 No text-on-text collisions | 2/5 | WARN | 3 overlapping text boxes |
| D5 No internal experiment codes in the artwork | 3/3 | PASS | clean |
| D6 Sample size stated per panel, or exempt with a reason | 2/2 | PASS | 3 'n = ...' annotations for 3 of 4 panels; exempt:  (key to the marks above) |
| E1 Caption within the venue's word limit, with a bold lead-in | 4/4 | PASS | 60 words, 0 in mandatory sentences, 60 counted; limit 60 on ieee_access; lead-in yes |
| E2 Manifest states the figure's one-sentence message | 3/3 | PASS | Most of ViT-Tiny's source gap is symmetric on both CIFAR sets.... |
| E3 Structural comparison against the liked reference and the catalogue | 3/3 | PASS | 6/6 richness items pass; distance to the liked reference 0.002 (0/5 on the disliked side); catalogue 0.237 |

F: kar/cm² 3.54 [2.30-4.30] · yazı kutusu 0.20 [0.13-0.28] · sayısal 0.35 · veri alanı 0.48 · derinlik 2 · akış 0/0 etiketli · ton 0.85 [0.86-0.92] · mürekkep 0.105 | beğeniye uzaklık 0.00 (0/5 beğenilmeyen tarafında) | eşikler tamam

## Cross-figure consistency: PASS
- 19 figures share one design system

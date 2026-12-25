<!-- scoring: ayarli -->
# Figure QC report

Generated 2026-12-25T12:12:12+00:00; verdict from the ayarli scoring; both scorings are shown, 90 is the line.

| Figure | Adjusted | Strict | Strict ceiling | Verdict | Strict verdict | Blocking | Warnings |
|---|---:|---:|---|---|---|---|---:|
| fig12_estimates_forest | 94.0 | 94.0 | 100/100 = 100.0 (90 = 90) | PASS | PASS | - | 0 |

## fig12_estimates_forest -- ayarli: 94.0/100 PASS (ceiling 100/100 = 100.0)

| Check | Pts | Status | Detail |
|---|---:|---|---|
| A1 Placed scale within 2% of 1.000 | 6/6 | PASS | kind double: canvas 503.23pt, venue 503.23pt, scale 1.0000 |
| A2 Minimum rendered type >= 8pt | 8/8 | PASS | smallest 8.00pt on '−0.6' |
| A3 All sizes on the derived 3-step scale | 4/4 | PASS | sizes [8.0, 9.0] [style H sizes [8.0, 8.4, 9.0]] |
| A4 Height within the float budget (no tolerance) | 4/4 | PASS | 3.528in vs budget 6.509in |
| A5 No dead margin band over 6% | 4/4 | PASS | margins balanced |
| A6 Panel frames aligned | 4/4 | PASS | single panel |
| B1 Every colour bound in the palette | 5/5 | PASS | 9 colours, all bound |
| B2 CVD separation, or redundant channels | 5/5 | PASS | worst CVD dE 22.8 (mitigated by marker/linestyle/hatch) |
| B3 Greyscale separation, or redundant channels | 4/4 | PASS | worst dL* 13.0 |
| B4 Every series has a non-colour channel | 3/3 | PASS | all series redundant |
| B5 Low-contrast series carry direct labels | 3/3 | PASS | ok |
| C1 Fonts embedded, zero Type 3 | 6/6 | PASS | 2 fonts, all embedded |
| C2 All four formats, PNG above the dpi floor | 4/4 | PASS | have ['pdf', 'eps', 'svg', 'png'], PNG 600dpi |
| C3 Manuscript includes the vector asset | 4/4 | PASS | includes ../figures_v3/fig12_estimates_forest.pdf |
| C4 Filename matches rendered figure number | 0/3 | WARN | fig12_estimates_forest: a main-text figure name ends in _visio or _chart |
| C5 Manifest present, no AI render, no icon fonts | 3/3 | PASS | provenance=computed |
| D1 No dual axis | 4/4 | PASS | built with figspec, which blocks twinx |
| D2 Axis conventions | 3/3 | PASS | enforced by figspec at draw time |
| D3 Error-bar semantics declared | 3/3 | PASS | no error bars drawn |
| D4 No text-on-text collisions | 4/5 | WARN | 1 overlapping text boxes |
| D5 No internal experiment codes in the artwork | 3/3 | PASS | clean |
| D6 Sample size stated per panel, or exempt with a reason | 2/2 | PASS | 1 'n = ...' annotations for 1 of 7 panels; exempt:  (key to the marks above); H1, A(σ, scr) (the six rows are conditions of one estimate); H2, I(σ) (the six rows are conditions of one estimate); H3, A(ρ) (the six rows are conditions of one estimate); ImageNetV2, descriptive (one model pair per row, image bootstrap); K-b, two data sets, two scales (three seeds per data set, as in the panel to the left) |
| E1 Caption within the venue's word limit, with a bold lead-in | 2/4 | WARN | 122 words, 0 in mandatory sentences, 122 counted; limit 60 on ieee_access; lead-in yes |
| E2 Manifest states the figure's one-sentence message | 3/3 | PASS | H1 and H2 keep their predicted sizes and H3 its equivalence band in every condit... |
| E3 Structural comparison against the liked reference and the catalogue | 3/3 | PASS | 5/5 richness items pass; distance to the liked reference 0.407 (2/5 on the disliked side); catalogue 19.013 |

## fig12_estimates_forest -- kati: 94.0/100 PASS (ceiling 100/100 = 100.0)

| Check | Pts | Status | Detail |
|---|---:|---|---|
| A1 Placed scale within 2% of 1.000 | 6/6 | PASS | kind double: canvas 503.23pt, venue 503.23pt, scale 1.0000 |
| A2 Minimum rendered type >= 8pt | 8/8 | PASS | smallest 8.00pt on '−0.6' |
| A3 All sizes on the derived 3-step scale | 4/4 | PASS | sizes [8.0, 9.0] |
| A4 Height within the float budget (no tolerance) | 4/4 | PASS | 3.528in vs budget 6.509in |
| A5 No dead margin band over 6% | 4/4 | PASS | margins balanced |
| A6 Panel frames aligned | 4/4 | PASS | single panel |
| B1 Every colour bound in the palette | 5/5 | PASS | 9 colours, all bound |
| B2 CVD separation, or redundant channels | 5/5 | PASS | worst CVD dE 22.8 (mitigated by marker/linestyle/hatch) |
| B3 Greyscale separation, or redundant channels | 4/4 | PASS | worst dL* 13.0 |
| B4 Every series has a non-colour channel | 3/3 | PASS | all series redundant |
| B5 Low-contrast series carry direct labels | 3/3 | PASS | ok |
| C1 Fonts embedded, zero Type 3 | 6/6 | PASS | 2 fonts, all embedded |
| C2 All four formats, PNG above the dpi floor | 4/4 | PASS | have ['pdf', 'eps', 'svg', 'png'], PNG 600dpi |
| C3 Manuscript includes the vector asset | 4/4 | PASS | includes ../figures_v3/fig12_estimates_forest.pdf |
| C4 Filename matches rendered figure number | 0/3 | WARN | fig12_estimates_forest: a main-text figure name ends in _visio or _chart |
| C5 Manifest present, no AI render, no icon fonts | 3/3 | PASS | provenance=computed |
| D1 No dual axis | 4/4 | PASS | built with figspec, which blocks twinx |
| D2 Axis conventions | 3/3 | PASS | enforced by figspec at draw time |
| D3 Error-bar semantics declared | 3/3 | PASS | no error bars drawn |
| D4 No text-on-text collisions | 4/5 | WARN | 1 overlapping text boxes |
| D5 No internal experiment codes in the artwork | 3/3 | PASS | clean |
| D6 Sample size stated per panel, or exempt with a reason | 2/2 | PASS | 1 'n = ...' annotations for 1 of 7 panels; exempt:  (key to the marks above); H1, A(σ, scr) (the six rows are conditions of one estimate); H2, I(σ) (the six rows are conditions of one estimate); H3, A(ρ) (the six rows are conditions of one estimate); ImageNetV2, descriptive (one model pair per row, image bootstrap); K-b, two data sets, two scales (three seeds per data set, as in the panel to the left) |
| E1 Caption within the venue's word limit, with a bold lead-in | 2/4 | WARN | 122 words, 0 in mandatory sentences, 122 counted; limit 60 on ieee_access; lead-in yes |
| E2 Manifest states the figure's one-sentence message | 3/3 | PASS | H1 and H2 keep their predicted sizes and H3 its equivalence band in every condit... |
| E3 Structural comparison against the liked reference and the catalogue | 3/3 | PASS | 5/5 richness items pass; distance to the liked reference 0.407 (2/5 on the disliked side); catalogue 19.013 |

F: kar/cm² 4.44 [2.30-4.30] · yazı kutusu 0.25 [0.13-0.28] · sayısal 0.41 · veri alanı 0.46 · derinlik 1 · akış 0/0 etiketli · ton 0.13 [0.86-0.92] · mürekkep 0.077 | beğeniye uzaklık 0.41 (2/5 beğenilmeyen tarafında) | eşikler tamam

## Cross-figure consistency: PASS
- 19 figures share one design system

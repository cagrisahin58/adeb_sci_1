<!-- scoring: ayarli -->
# Figure QC report

Generated 2026-12-25T00:58:07+00:00; verdict from the ayarli scoring; both scorings are shown, 90 is the line.

| Figure | Adjusted | Strict | Strict ceiling | Verdict | Strict verdict | Blocking | Warnings |
|---|---:|---:|---|---|---|---|---:|
| fig14_protocol_sets | 95.0 | 95.0 | 100/100 = 100.0 (90 = 90) | PASS | PASS | - | 0 |

## fig14_protocol_sets -- ayarli: 95.0/100 PASS (ceiling 100/100 = 100.0)

| Check | Pts | Status | Detail |
|---|---:|---|---|
| A1 Placed scale within 2% of 1.000 | 6/6 | PASS | kind double: canvas 503.23pt, venue 503.23pt, scale 1.0000 |
| A2 Minimum rendered type >= 8pt | 8/8 | PASS | smallest 8.00pt on '0' |
| A3 All sizes on the derived 3-step scale | 4/4 | PASS | sizes [8.0, 9.0] [style H sizes [8.0, 8.4, 9.0]] |
| A4 Height within the float budget (no tolerance) | 4/4 | PASS | 3.022in vs budget 6.509in |
| A5 No dead margin band over 6% | 4/4 | PASS | margins balanced |
| A6 Panel frames aligned | 4/4 | PASS | single panel |
| B1 Every colour bound in the palette | 5/5 | PASS | 9 colours, all bound |
| B2 CVD separation, or redundant channels | 5/5 | PASS | worst CVD dE 12.9 (mitigated by marker/linestyle/hatch) |
| B3 Greyscale separation, or redundant channels | 4/4 | PASS | worst dL* 17.3 |
| B4 Every series has a non-colour channel | 3/3 | PASS | all series redundant |
| B5 Low-contrast series carry direct labels | 3/3 | PASS | ok |
| C1 Fonts embedded, zero Type 3 | 6/6 | PASS | 2 fonts, all embedded |
| C2 All four formats, PNG above the dpi floor | 4/4 | PASS | have ['pdf', 'eps', 'svg', 'png'], PNG 600dpi |
| C3 Manuscript includes the vector asset | 4/4 | PASS | includes ../figures_v3/fig14_protocol_sets.pdf |
| C4 Filename matches rendered figure number | 0/3 | WARN | fig14_protocol_sets: a main-text figure name ends in _visio or _chart |
| C5 Manifest present, no AI render, no icon fonts | 3/3 | PASS | provenance=computed |
| D1 No dual axis | 4/4 | PASS | built with figspec, which blocks twinx |
| D2 Axis conventions | 3/3 | PASS | enforced by figspec at draw time |
| D3 Error-bar semantics declared | 3/3 | PASS | no error bars drawn |
| D4 No text-on-text collisions | 5/5 | PASS | clean |
| D5 No internal experiment codes in the artwork | 3/3 | PASS | clean |
| D6 Sample size stated per panel, or exempt with a reason | 2/2 | PASS | 0 'n = ...' annotations for 0 of 6 panels; exempt:  (key to the marks above); CIFAR-10 (the number of seed pairs is printed below the title); CIFAR-10, L2 (the number of seed pairs is printed below the title); CIFAR-100 (the number of seed pairs is printed below the title); Conditioning sets (set sizes are printed on the bars); SVHN (the number of seed pairs is printed below the title) |
| E1 Caption within the venue's word limit, with a bold lead-in | 2/4 | WARN | 71 words, 0 in mandatory sentences, 71 counted; limit 60 on ieee_access; lead-in yes |
| E2 Manifest states the figure's one-sentence message | 3/3 | PASS | Four nested evaluation sets give four different asymmetries for the same attacks... |
| E3 Structural comparison against the liked reference and the catalogue | 3/3 | PASS | 5/5 richness items pass; distance to the liked reference 0.439 (2/5 on the disliked side); catalogue 21.06 |

## fig14_protocol_sets -- kati: 95.0/100 PASS (ceiling 100/100 = 100.0)

| Check | Pts | Status | Detail |
|---|---:|---|---|
| A1 Placed scale within 2% of 1.000 | 6/6 | PASS | kind double: canvas 503.23pt, venue 503.23pt, scale 1.0000 |
| A2 Minimum rendered type >= 8pt | 8/8 | PASS | smallest 8.00pt on '0' |
| A3 All sizes on the derived 3-step scale | 4/4 | PASS | sizes [8.0, 9.0] |
| A4 Height within the float budget (no tolerance) | 4/4 | PASS | 3.022in vs budget 6.509in |
| A5 No dead margin band over 6% | 4/4 | PASS | margins balanced |
| A6 Panel frames aligned | 4/4 | PASS | single panel |
| B1 Every colour bound in the palette | 5/5 | PASS | 9 colours, all bound |
| B2 CVD separation, or redundant channels | 5/5 | PASS | worst CVD dE 12.9 (mitigated by marker/linestyle/hatch) |
| B3 Greyscale separation, or redundant channels | 4/4 | PASS | worst dL* 17.3 |
| B4 Every series has a non-colour channel | 3/3 | PASS | all series redundant |
| B5 Low-contrast series carry direct labels | 3/3 | PASS | ok |
| C1 Fonts embedded, zero Type 3 | 6/6 | PASS | 2 fonts, all embedded |
| C2 All four formats, PNG above the dpi floor | 4/4 | PASS | have ['pdf', 'eps', 'svg', 'png'], PNG 600dpi |
| C3 Manuscript includes the vector asset | 4/4 | PASS | includes ../figures_v3/fig14_protocol_sets.pdf |
| C4 Filename matches rendered figure number | 0/3 | WARN | fig14_protocol_sets: a main-text figure name ends in _visio or _chart |
| C5 Manifest present, no AI render, no icon fonts | 3/3 | PASS | provenance=computed |
| D1 No dual axis | 4/4 | PASS | built with figspec, which blocks twinx |
| D2 Axis conventions | 3/3 | PASS | enforced by figspec at draw time |
| D3 Error-bar semantics declared | 3/3 | PASS | no error bars drawn |
| D4 No text-on-text collisions | 5/5 | PASS | clean |
| D5 No internal experiment codes in the artwork | 3/3 | PASS | clean |
| D6 Sample size stated per panel, or exempt with a reason | 2/2 | PASS | 0 'n = ...' annotations for 0 of 6 panels; exempt:  (key to the marks above); CIFAR-10 (the number of seed pairs is printed below the title); CIFAR-10, L2 (the number of seed pairs is printed below the title); CIFAR-100 (the number of seed pairs is printed below the title); Conditioning sets (set sizes are printed on the bars); SVHN (the number of seed pairs is printed below the title) |
| E1 Caption within the venue's word limit, with a bold lead-in | 2/4 | WARN | 71 words, 0 in mandatory sentences, 71 counted; limit 60 on ieee_access; lead-in yes |
| E2 Manifest states the figure's one-sentence message | 3/3 | PASS | Four nested evaluation sets give four different asymmetries for the same attacks... |
| E3 Structural comparison against the liked reference and the catalogue | 3/3 | PASS | 5/5 richness items pass; distance to the liked reference 0.439 (2/5 on the disliked side); catalogue 21.06 |

F: kar/cm² 4.41 [2.30-4.30] · yazı kutusu 0.25 [0.13-0.28] · sayısal 0.46 · veri alanı 0.85 · derinlik 1 · akış 0/0 etiketli · ton 0.04 [0.86-0.92] · mürekkep 0.084 | beğeniye uzaklık 0.44 (2/5 beğenilmeyen tarafında) | eşikler tamam

## Cross-figure consistency: PASS
- 19 figures share one design system

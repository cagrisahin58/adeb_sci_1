# IEEE Access Pre-Submission Checklist

**Manuscript:** Less a Weak Source than a Different One: Vulnerability, Similarity and Direction in CNN-ViT Adversarial Transfer under an Architecture-by-Initialization Design

**Target:** IEEE Access (Open Access, Single-Blind Review), Research Article

**Date:** 2026-10-31 (rewritten after the council round and the 31.10 reviewer panel; the 2026-10-04 version carried the previous title and the "conditioning set / source effect" framing and is kept in `raporlar/hakem_konsey_2026-10-31/_gonderim_eski_2026-10-04/`)

> **2026-10-31 notu.** Makale bugün O1 manşetiyle yeniden yazıldı ve başlığı
> değişti. Bu klasördeki dört belge (`cover_letter.tex`, `highlights.txt`,
> `declarations.txt`, bu liste) yeni başlığa, yeni özete ve brif 12 §2'deki
> iddia sınırına göre yeniden yazıldı; `suggested_reviewers.md` ve
> `author_biographies.tex` güncellendi. Belgelerin makaleyle tutarlılığını
> `scripts/gonderim_tutarlilik.py` (kapı 7) denetler. Aşağıdaki sayılar
> 25.12.2026 tarihli `main.pdf` ve `main.bbl` üzerinden güncellendi.

---

## 0. Upload Precondition

- [ ] **No upload before both of these arrive:** the second author's written approval of the submitted version (the cover letter states that both authors have approved it) and the second author's confirmation of the funding statement (`declarations.txt` §6, "no specific grant").
- [ ] **Açık depo ikinci sürümle güncellenmeden (push) gönderim yapılmaz; adres açılıp ikinci ek belgelerinin göründüğü doğrulanır.** (Repository: https://github.com/cagrisahin58/cnn-vit-robustness-protocols. The manuscript, the cover letter and `declarations.txt` §2-3 already state that the registration text, deviation records, cell tables, scripts, verdict table and analysis outputs of the second addendum and the scripts and outputs of the exploratory analyses are there; the manuscript and `declarations.txt` also list the reference sheet from which the reported numbers are taken.)

---

## 1. Manuscript Format and Content

- [x] IEEE Access LaTeX template (`ieeeaccess.cls`, mandatory)
- [x] Title matches across manuscript, cover letter, highlights, declarations and this list (gate 7)
- [x] Abstract within the 250-word limit: 250 words (EN), checked by `scripts/check_abstract_body.py` on 2026-12-25
- [x] Abstract and Index Terms render in the PDF (gate 8, `check_pdf_render.py`)
- [x] Index terms: 7 (adversarial robustness, transfer attacks, transferability, Vision Transformer, convolutional neural networks, pre-registration, evaluation methodology)
- [x] Sections: Introduction, Related Work, Methodology, Experiments, Computational Details, Discussion, Conclusion, Appendix; Data and Code Availability; Acknowledgment
- [x] Generative AI use disclosed in the Acknowledgment, with a citation to the system, and in the cover letter
- [ ] **Author biographies complete.** Two `IEEEbiographynophoto` blocks are present; the second author's degrees and years are missing (reviewer panel A13). Photos and the `IEEEbiography` environment are added after acceptance.
- [ ] **ORCID iDs for all authors** (the submitting author must have ORCID linked to the IEEE account)
- [x] References in IEEE style (`IEEEtran.bst`): 95 entries in `main.bbl` (2026-12-25), conference and journal names abbreviated in IEEE style

## 2. Length

- [x] Page count: **26 pages** in `ieeeaccess.cls` (`main.pdf`, 2026-12-25; 32 on 2026-12-24). The main text ends on page 22, the appendices on page 24 and the references on page 26.
- [ ] **Page rule of the journal.** IEEE Access sets no hard limit but strongly recommends fewer than 20 pages. The 2026 submission checklist (item 17) states that submissions over 20 pages undergo initial editorial review and may be returned as a draft for length reduction or a written justification. The FAQ on the same page asks authors who have a special reason to exceed 20 pages, not counting appendices and supplementary material, to send a pre-submission inquiry to the Editor-in-Chief first (https://ieeeaccess.ieee.org/authors/submission-guidelines/, read on 2026-12-25). The main text is about two pages over, so the inquiry is to be sent before the upload; the written justification is in the cover letter.
- [x] Reviewer panel B18: the repetitions in the methodology and discussion sections were trimmed in the revision of 2026-12-25 (`raporlar/hakem_2026-12-25/03_metin_revizyonu.md`).

## 3. Figures and Tables

- [x] 16 figures, all vector PDF, from the figure set v3 (on 2026-12-25 the timeline, the second addendum's sensitivity plot and the protocol-by-setting plot were merged into Figures 5, 11 and 13); 14 table environments (two gradient tables of Appendix A were merged into Table 10)
- [ ] **Flat figure paths for upload** (reviewer panel A13). The manuscript reads all 16 figures from `../figures_v3/` (file names in the table below; the file numbers follow the earlier order); for the source ZIP they must be copied next to `main.tex` and the paths flattened.
- [ ] Font size at least 6.5 pt in every figure and the arrow from (c) to (d) in the study overview (reviewer panel A12, visio-cizici round). Font size: all figures of the v3 set of 2026-12-24 passed the printed-PDF check (`raporlar/sekil_v3_2026-12-24/02_cizim.md`); the check has to be repeated for the figures merged on 2026-12-25 (`raporlar/hakem_2026-12-25/05_sekil_birlestirme.md`), and the arrow item is to be re-read against the new Figure 1, whose panel (e) was removed
- [ ] Grayscale readability check

Drawing drafts package for the submission: `paper/submission/Drawing_drafts_v3` (the packages `Drawing_drafts` and `Drawing_drafts_v2` belong to earlier figure sets and stay in place).

Figures used by the manuscript (2026-12-25, figure set v3; the file numbers follow an earlier order):

| Figure | Folder | File |
|---|---|---|
| 1 | figures_v3 | fig1_study_overview.pdf |
| 2 | figures_v3 | fig2_design_recipe.pdf |
| 3 | figures_v3 | fig3_decomposition_schematic.pdf |
| 4 | figures_v3 | fig4_panel_members.pdf |
| 5 | figures_v3 | fig5_registry_map.pdf |
| 6 | figures_v3 | fig7_source_gap_split.pdf |
| 7 | figures_v3 | fig8_similarity_matrix.pdf |
| 8 | figures_v3 | fig9_cells_interaction.pdf |
| 9 | figures_v3 | fig10_attack_side.pdf |
| 10 | figures_v3 | fig11_gradient_alignment.pdf |
| 11 | figures_v3 | fig12_estimates_forest.pdf |
| 12 | figures_v3 | addendum_sigma_omega.pdf |
| 13 | figures_v3 | fig14_protocol_sets.pdf |
| 14 | figures_v3 | fig15_spread_clean_gap.pdf |
| 15 | figures_v3 | fig16_epsilon_sweep.pdf |
| 16 | figures_v3 | fig17_feature_degradation.pdf |

The Turkish mirror (`paper/manuscript_tr`) uses the same 16 figure files with English labels and Turkish captions; Turkish-labelled figures follow in the second round (plan 12.6).

## 4. References

- [x] No unresolved citations in the last compilation (2026-12-25)
- [x] Citation check of 2026-10-31 (`raporlar/atif_2026-10-31/rapor.md`); `sahin2026behavioral` (presented at ATEEC 2026, listed as "to be published") cannot be verified externally until the proceedings appear
- [ ] `aldahdooh2026adversarial`: only the abstract of the journal version could be read (2026-12-25; it states the cited finding); the full text is to be read once before submission
- [ ] Reviewer panel B12: the keys of Awad, Springer and Zhang to be confirmed in the next citation round
- [ ] DOIs added where available (recommended)

## 5. Declarations and Statements

- [x] Data availability: manuscript (Data and Code Availability) and `declarations.txt` §1, same scope (CIFAR-10, CIFAR-100, SVHN, ImageNetV2; RobustBench checkpoints; timm initializations)
- [x] **Code availability.** Published on 2026-11-07: https://github.com/cagrisahin58/cnn-vit-robustness-protocols (initial release f1bcb81 built from development commit dc12ef2 with `scripts/acik_depo_kur.sh`; 1,127 files, 36 MB; HTTPS 200). The manuscript (`main.tex`, EN and TR), the cover letter and `declarations.txt` §2-3 now say "are available at" and keep the time-stamped development commits e32f2ce and 7325419 as a second anchor. Since 2026-12-25 all three state that the documents, scripts and outputs of the second addendum (a65507f) and of the exploratory analyses are in the public repository, and that per-sample records are released only for the first two stages; this becomes true with the second release (§0).
  - [ ] Repository created on GitHub under `cagrisahin58` and published (user)
  - [ ] `bash scripts/acik_depo_kur.sh --dry-run` read, then `bash scripts/acik_depo_kur.sh` run and the printed `git push` lines executed (user)
  - [ ] The URL returns 200 (`curl -s -o /dev/null -w '%{http_code}' https://github.com/cagrisahin58/cnn-vit-robustness-protocols`)
  - [ ] README.md and CITATION.cff in the published repository carry the new title
  - [x] Repository public before upload; "upon acceptance" wording switched back to "are available at" in the cover letter, `declarations.txt` §2-3 and `main.tex` (EN and TR) on 2026-11-07.
- [x] Pre-registration statement: `declarations.txt` §3, consistent with Section III "Pre-Registration" of the manuscript
- [x] Conflict of interest: none declared
- [ ] Funding: "no specific grant" to be confirmed with the co-author (upload precondition, §0)

## 6. Conference Extension and Overlap

- [x] **Conference extension declared.** A preliminary version (CIFAR-10, the ResNet-18 and ViT-Tiny pair only) was presented at ATEEC 2026 and will appear in its proceedings, to be published by IEEE (author's statement, 2026-12-25). The manuscript cites it (Introduction, last paragraph), the cover letter and `declarations.txt` §4 declare it, and the manuscript corrects one claim of it. The portal's prior-publication field must be filled at upload.
- [x] ATEEC status updated on 2026-12-25 (presented; proceedings to be published by IEEE): `sahin2026behavioral`, the sentence "presented at ATEEC 2026" in the manuscript, the cover letter, `declarations.txt` §4 and the string in `scripts/bildiri_tutarlilik.py` were changed together.
- [ ] When the proceedings appear: add the proceedings title, pages and DOI to `sahin2026behavioral`.
- [ ] Check the journal's current rule for articles that extend a conference paper (summary of differences, uploading the conference paper as a supporting file); `paper/bildiri/bildiri.pdf` is ready to upload.
- [ ] Similarity check (iThenticate) to be read against the conference version
- [x] Consistency between the conference paper and the manuscript is monitored by `scripts/bildiri_tutarlilik.py` (gate 5); the conference paper itself is not edited.

## 7. IEEE Access Portal

- [ ] IEEE Author Portal account and ORCID link
- [ ] Article type "Research Article"
- [ ] APC source confirmed (standard IEEE Access APC; check member and institutional discounts at upload)
- [ ] Suggested reviewers entered from `suggested_reviewers.md` after their affiliations and e-mail addresses are re-checked

## 8. Copyright and Licensing

- [ ] Creative Commons license (CC BY 4.0) selected in the portal
- [ ] IEEE electronic copyright form completed in production

## 9. Submission Files

| File | Format | Status |
|---|---|---|
| Manuscript PDF | PDF | [x] compiled 2026-12-25 |
| LaTeX source | ZIP (main.tex, macros_konsey.tex, sections/, references.bib, class files, figures) | [ ] figure paths to be flattened (A13) |
| Cover letter | PDF from `cover_letter.tex` | [x] revised 2026-12-25 |
| Highlights | TXT | [x] revised 2026-12-25 (optional for IEEE Access) |
| Declarations | TXT | [x] revised 2026-12-25 (statements 1 to 3) |
| Suggested reviewers | portal entry | [ ] re-check contact data |

## 10. Final Review Before Submit

- [x] Title identical across manuscript and submission documents (gate 7)
- [ ] Author names and order consistent in manuscript, portal and cover letter
- [ ] Upload precondition of §0 met (second author's approval and funding confirmation)
- [x] No open TODO in the manuscript (reviewer panel A14: the only remaining match, in `sections/07_appendix.tex`, records a closed item)
- [ ] The reviewer panel's open items that need the reference sheet (A2-A6, A9, A10) are either completed or their sentences stay without numbers
- [x] All gates run by `bash scripts/kapilar.sh`; see `raporlar/hakem_konsey_2026-10-31/gonderim_paketi_notu.md` for the 2026-10-31 state

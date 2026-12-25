# Drawing drafts (figure set v3)

This supplementary package holds the drawing files of figure set v3 of the manuscript "Less a Weak Source than a Different One: Vulnerability, Similarity and Direction in CNN-ViT Adversarial Transfer under an Architecture-by-Initialization Design".
The five schematics (visio/) were drawn in Microsoft Visio as vector shapes; the coordinates were read back from
Visio by a millimetre controller before export, and the PDF exported with each draft is byte-identical to the
installed figure. The eleven data figures (charts/) were drawn by a script from the result files on a millimetre
card layout; charts/ gives the vector drawing, the manifest and the millimetre check of each. File names keep the build order of the set, in which three figures were later merged into others (numbers 6 and 13 are
not used); the table gives the number each figure has in the built
manuscript. Manifests are .fig.json files (size, panels, colours); evidence/ holds the evidence file of every figure
(.kanit.json: printed values with source file and key) and the manifests of the schematics. For double-blind review the author fields of the
document properties (docProps/core.xml) were emptied in these .vsdx copies; every other part is byte-identical to
the draft. Figure 1 embeds four test images each of CIFAR-10 and CIFAR-100; no image was generated or edited, and
no ImageNetV2 image is reproduced.

| Figure | File | Content | SHA-256 |
| --- | --- | --- | --- |
| Figure 1 | visio/fig1_study_overview.vsdx | Visio drawing | 7406237b2d503020d7ae894310f8d6de2f8cbb5461dd27b43b557b87975ec045 |
| Figure 1 | evidence/fig1_study_overview.fig.json | figure manifest | 6470261cf9f65be80512883ffffc92b1138f269f4035086658462316be5a4763 |
| Figure 1 | evidence/fig1_study_overview.kanit.json | evidence file | 5dc727fac17079d7b98ad2b89906887db089dde533044a94e54711bf492e43b1 |
| Figure 2 | visio/fig2_design_recipe.vsdx | Visio drawing | fca995cf0746c678f8e1028d7d4656f84dd7441b34960942dfb1eb49bf324fdf |
| Figure 2 | evidence/fig2_design_recipe.fig.json | figure manifest | 05fcaa351962484ea01d0b595e60bce7a0202456c59b28bc107b8965b6a3625f |
| Figure 2 | evidence/fig2_design_recipe.kanit.json | evidence file | 6f3565786e9d1ddbaafb8d0f223d668cf663d516d2c7b936d0777aa44a6c581f |
| Figure 3 | visio/fig3_decomposition_schematic.vsdx | Visio drawing | 1360f0b3431b6a1c6e8f6090f8018cd44d9f52ca42ee6d4df1a02d69530bd026 |
| Figure 3 | evidence/fig3_decomposition_schematic.fig.json | figure manifest | fc3927004d8e4edcd233cf97f26308744a294b7bb0a8f04e717ae974dca3e3ed |
| Figure 3 | evidence/fig3_decomposition_schematic.kanit.json | evidence file | c632358282bcff496cc9289c0411af85001068394ea7f46aa6b9d528d1e27ccc |
| Figure 4 | visio/fig4_panel_members.vsdx | Visio drawing | 844f05b3560378b838e97df1dfe92b396f80804eccd746f5d5dae12c175d5ca3 |
| Figure 4 | evidence/fig4_panel_members.fig.json | figure manifest | 9575086180c383b2410990f46d039c5464f81a55e494fd8b0d1659c55261e6e9 |
| Figure 4 | evidence/fig4_panel_members.kanit.json | evidence file | 45d92b69c0f73286ade54ec95654656757b5a23a69430907c9a7499e8af2a7b1 |
| Figure 5 | visio/fig5_registry_map.vsdx | Visio drawing | ee350ae00449d4fff68c9f07463f856afea61bc9d0f146060d19586b3c4d54e4 |
| Figure 5 | evidence/fig5_registry_map.fig.json | figure manifest | 4a6c80e1191bbcc95fb8a6b088040fe361fabb9873d030b75905f651d1706b01 |
| Figure 5 | evidence/fig5_registry_map.kanit.json | evidence file | 3218086d2f31d5e4450e9946e6ec3a058d2774e7e33920dcc5eafc7f3b706dfc |
| Figure 6 | charts/fig7_source_gap_split.svg | vector drawing | 842399ff5e65aece86e2b2c0a82f4fa96f979453bc0a8d77c73fcba42ac1f5a4 |
| Figure 6 | charts/fig7_source_gap_split.fig.json | figure manifest | 543d6c4ea658b5feccfdeac1edb6adedf28d36c53ffafeba84aecad272495042 |
| Figure 6 | charts/fig7_source_gap_split.mm.json | millimetre check | f325d1373309e3e9218231a2567eb18f8e6ade8530c5a6d338e7500c45cde9a5 |
| Figure 6 | evidence/fig7_source_gap_split.kanit.json | evidence file | a2aa803e2f20c45f83b01e531bc26e7ecc09af6e288c378001815e416a682a44 |
| Figure 7 | charts/fig8_similarity_matrix.svg | vector drawing | 77ea45e582c14cf9762ea36425e8e3a5dae40041f1b56ad1c156ca2f862d9223 |
| Figure 7 | charts/fig8_similarity_matrix.fig.json | figure manifest | fd7b6a9bd138d934830b294af74a17c565baca51fcd9084431e1e916b9c8e0c5 |
| Figure 7 | charts/fig8_similarity_matrix.mm.json | millimetre check | 5c6709d8c43d909f5818cbb08eb067186b2b0b6c9637112d5728b1e940c16e66 |
| Figure 7 | evidence/fig8_similarity_matrix.kanit.json | evidence file | 743fec172af18b813769fa6e2aa03346a8ddf6c5176a008d3398eca40a806b12 |
| Figure 8 | charts/fig9_cells_interaction.svg | vector drawing | a23f735cdcaccc95cd49581d21d927fbae7d338fbf463689eb571a466fad5b3a |
| Figure 8 | charts/fig9_cells_interaction.fig.json | figure manifest | c1c8b33d8f22c75c14bed80d1b5f04c767c39f798857a454b05fb0a5051c977f |
| Figure 8 | charts/fig9_cells_interaction.mm.json | millimetre check | cdb8523f2c33a2a6d499defe69a2febcfe78a2dce5148b51e4c4ba12dead037a |
| Figure 8 | evidence/fig9_cells_interaction.kanit.json | evidence file | 5fb2ea96ce636b842e4f07a6bdb7d648e2c6c1733a726d5f69d1642803197fff |
| Figure 9 | charts/fig10_attack_side.svg | vector drawing | d82dccec380b0bc82e7d431ca632aa49e2b1894a9fe5f1397e3b089de7e177ef |
| Figure 9 | charts/fig10_attack_side.fig.json | figure manifest | 925fd9d550577fe4a6914e5227316bc45a1077ef57bb485910801899348e9d73 |
| Figure 9 | charts/fig10_attack_side.mm.json | millimetre check | 7cbf439b36467c71a232ac9a4ebc6725b453055efac5c6b7c98b72564ff8b0d2 |
| Figure 9 | evidence/fig10_attack_side.kanit.json | evidence file | 985de283dcb84d23a525f87ce352d21fd8cda5aa82cc7a27f2db63a602b3f286 |
| Figure 10 | charts/fig11_gradient_alignment.svg | vector drawing | 53ae6efb79a8cf66dc9e737dcd5aff16bdee5fe1a962956564dc425fdb1cdf3d |
| Figure 10 | charts/fig11_gradient_alignment.fig.json | figure manifest | c465649e4e304e81febf1b2ba724b7240688c3fd43812879ab168bb9db0c98ba |
| Figure 10 | charts/fig11_gradient_alignment.mm.json | millimetre check | b56d6c9e9a45637bdbc973e68ff15ec0324b1409034bb4e48ccc3156656c8592 |
| Figure 10 | evidence/fig11_gradient_alignment.kanit.json | evidence file | 137e477ccfe42af007d12e2a94a4d0ee881de8339c869a70d3d0fc8d6dc4c6ec |
| Figure 11 | charts/fig12_estimates_forest.svg | vector drawing | 89b6d118468f57964b881e6b01b49bf7b5f34d59b3eeb82f37c3deaaff22ed31 |
| Figure 11 | charts/fig12_estimates_forest.fig.json | figure manifest | d20b03e7aa9b2b1eeb5e50573860d8699525f93a1098b36e35598ec5de818e24 |
| Figure 11 | charts/fig12_estimates_forest.mm.json | millimetre check | b4fb1d3d5379042706ec1459463ccd6c2d0961ebd86c21b0f4ca24e8be357993 |
| Figure 11 | evidence/fig12_estimates_forest.kanit.json | evidence file | ccab4793a81fd41c9d2ef28b34baa241ae0f72462d8c98a6861006b3a233c197 |
| Figure 12 | charts/addendum_sigma_omega.svg | vector drawing | dfeef054882b350e7a65be427c8c51083677435a1c0789ef7deb97a7c1a7ff76 |
| Figure 12 | charts/addendum_sigma_omega.fig.json | figure manifest | 6628d0182dd9350eb4e54f6b2458dce5287a6aba0c69773f47c7f08b723e8614 |
| Figure 12 | charts/addendum_sigma_omega.mm.json | millimetre check | 9332298c6d511ff5ed9761369977788dae1f9b3c7b40d1c990d63dd0fd783014 |
| Figure 12 | evidence/addendum_sigma_omega.kanit.json | evidence file | 3ed27536a979ef541c694b9a91547a1e5de0e978f416c4ca877816a37c5f2446 |
| Figure 13 | charts/fig14_protocol_sets.svg | vector drawing | 5c479293ad22edebd39376f1ff9c4381e159678dd030d3f388c137960c5415d3 |
| Figure 13 | charts/fig14_protocol_sets.fig.json | figure manifest | c5db89de6947e5efdbf6f2c6ed73a63fe802ef627030ab82b0f261e396ad654f |
| Figure 13 | charts/fig14_protocol_sets.mm.json | millimetre check | 4a4198a2f01421c8ed7dd2f80d481971fa94972dd05c44eafb9575627f88b777 |
| Figure 13 | evidence/fig14_protocol_sets.kanit.json | evidence file | 210247b5dc5e69edd9dedb450da20d18199a40fd4e2695ae5a6612344afaf03c |
| Figure 14 | charts/fig15_spread_clean_gap.svg | vector drawing | 09e42cfd1222e73ee230f407aa430a88001222f383812d835b4a32f261c3e265 |
| Figure 14 | charts/fig15_spread_clean_gap.fig.json | figure manifest | c1fdc8fddd6d55c539f21dde64291d87769ef336608066a356f70f1d8e486912 |
| Figure 14 | charts/fig15_spread_clean_gap.mm.json | millimetre check | b52a5292553b4d4cae30e787073b7b0b6846609c158add4fa1fe74c744ffa04e |
| Figure 14 | evidence/fig15_spread_clean_gap.kanit.json | evidence file | ce0b58da2cff7fc14789c1ad43718d564fa515f6b384c88e43fe0182c1d83837 |
| Figure 15 | charts/fig16_epsilon_sweep.svg | vector drawing | c147f304b8cd71757980ae2479c0f913efadb18c063868d3e0b26d95d7d97b7c |
| Figure 15 | charts/fig16_epsilon_sweep.fig.json | figure manifest | 4c43fec5ca69caeeefa82f097c83ae1c9c653869341642d399397d383e10f877 |
| Figure 15 | charts/fig16_epsilon_sweep.mm.json | millimetre check | bef20ff995c8ffb02256602dbcc08313c962b85040422f56f53b672a4e31ae0f |
| Figure 15 | evidence/fig16_epsilon_sweep.kanit.json | evidence file | 07ea422961aadccedd33dbd7a9f55af8720bc4122118ed1348a46c7fbd925f64 |
| Figure 16 | charts/fig17_feature_degradation.svg | vector drawing | d82f65969982c8b2b3e26117da526a25fc963b2f84d8cdf5ef6ba7d203fb7b88 |
| Figure 16 | charts/fig17_feature_degradation.fig.json | figure manifest | 09a6be9dd42dabaec66c5656512d567e5ab7db5ab695bd4e9894646e65aa8de8 |
| Figure 16 | charts/fig17_feature_degradation.mm.json | millimetre check | dd4e0d88c74e374b0dd05f333defd1e5179c5ad244e2645cb6b6a30ba830436a |
| Figure 16 | evidence/fig17_feature_degradation.kanit.json | evidence file | c56021ee67819c6123ebac88bf9745366186bb04d2e6fa4ad436129948e9c037 |

SHA256SUMS.txt lists the same digests (`sha256sum -c SHA256SUMS.txt`).

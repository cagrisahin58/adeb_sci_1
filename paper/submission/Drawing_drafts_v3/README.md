# Drawing drafts (figure set v3)

This supplementary package holds the drawing files of figure set v3 of the manuscript "Less a Weak Source than a Different One: Vulnerability, Similarity and Direction in CNN-ViT Adversarial Transfer under an Architecture-by-Initialization Design".
The six schematics (visio/) were drawn in Microsoft Visio as vector shapes; the coordinates were read back from
Visio by a millimetre controller before export, and the PDF exported with each draft is byte-identical to the
installed figure. The thirteen data figures (charts/) were drawn by a script from the result files on a millimetre
card layout; charts/ gives the vector drawing, the manifest and the millimetre check of each. File names keep the build order of the set; the table gives the number each figure has in the built
manuscript. Manifests are .fig.json files (size, panels, colours); evidence/ holds the evidence file of every figure
(.kanit.json: printed values with source file and key) and the manifests of the schematics. For double-blind review the author fields of the
document properties (docProps/core.xml) were emptied in these .vsdx copies; every other part is byte-identical to
the draft. Figure 1 embeds four test images each of CIFAR-10 and CIFAR-100; no image was generated or edited, and
no ImageNetV2 image is reproduced.

| Figure | File | Content | SHA-256 |
| --- | --- | --- | --- |
| Figure 1 | visio/fig1_study_overview.vsdx | Visio drawing | 45b16c1e3e91117ea999d4566bce6878e60ceef2c552666f712958f0e9214125 |
| Figure 1 | evidence/fig1_study_overview.fig.json | figure manifest | e76b66a605c53e40c55e1361200514d7c8839c9e844e3901fa12a9ab1373ceca |
| Figure 1 | evidence/fig1_study_overview.kanit.json | evidence file | fe388777f25194a72b3f129397df05fe4fc99305e40cffc3521437221834dcca |
| Figure 2 | visio/fig2_design_recipe.vsdx | Visio drawing | fca995cf0746c678f8e1028d7d4656f84dd7441b34960942dfb1eb49bf324fdf |
| Figure 2 | evidence/fig2_design_recipe.fig.json | figure manifest | 05fcaa351962484ea01d0b595e60bce7a0202456c59b28bc107b8965b6a3625f |
| Figure 2 | evidence/fig2_design_recipe.kanit.json | evidence file | 6f3565786e9d1ddbaafb8d0f223d668cf663d516d2c7b936d0777aa44a6c581f |
| Figure 3 | visio/fig3_decomposition_schematic.vsdx | Visio drawing | 1360f0b3431b6a1c6e8f6090f8018cd44d9f52ca42ee6d4df1a02d69530bd026 |
| Figure 3 | evidence/fig3_decomposition_schematic.fig.json | figure manifest | fc3927004d8e4edcd233cf97f26308744a294b7bb0a8f04e717ae974dca3e3ed |
| Figure 3 | evidence/fig3_decomposition_schematic.kanit.json | evidence file | c632358282bcff496cc9289c0411af85001068394ea7f46aa6b9d528d1e27ccc |
| Figure 4 | visio/fig4_panel_members.vsdx | Visio drawing | 844f05b3560378b838e97df1dfe92b396f80804eccd746f5d5dae12c175d5ca3 |
| Figure 4 | evidence/fig4_panel_members.fig.json | figure manifest | 9575086180c383b2410990f46d039c5464f81a55e494fd8b0d1659c55261e6e9 |
| Figure 4 | evidence/fig4_panel_members.kanit.json | evidence file | 45d92b69c0f73286ade54ec95654656757b5a23a69430907c9a7499e8af2a7b1 |
| Figure 5 | visio/fig5_registry_map.vsdx | Visio drawing | 897bc00cf327ce5dbc2af01a01884b792ee1be8839dfac571479eb1059ee5715 |
| Figure 5 | evidence/fig5_registry_map.fig.json | figure manifest | 0f9cb9220ef22fe879eec4828b54ef3737871c49e3e9c756b4b0280da2cc4d6e |
| Figure 5 | evidence/fig5_registry_map.kanit.json | evidence file | 038cd59cca3fbb9c1868fe222436925834eb89e29fd54e58490716e898e900de |
| Figure 6 | visio/fig6_prereg_chain.vsdx | Visio drawing | 20f8329eec8a6a175b2c0aad0d412a534d5041387bf54a896dbdea59ef6ebdb7 |
| Figure 6 | evidence/fig6_prereg_chain.fig.json | figure manifest | 2d185ead6882a05c92bb6d82ca2d32c93ab06d77fe747255671e30ea3a5b6d38 |
| Figure 6 | evidence/fig6_prereg_chain.kanit.json | evidence file | 6d04252e38b61fe43ba0599b6131b6171b680302b35b82f874ce14d762c9b403 |
| Figure 7 | charts/fig7_source_gap_split.svg | vector drawing | a1c4b52cbefb4cea24a0435125132e4723283d12b73a80ebad9675770d584931 |
| Figure 7 | charts/fig7_source_gap_split.fig.json | figure manifest | 3c852a83e9e933c24e75f3539fb5aaba9493e047d2449facf7990b18cfe5c922 |
| Figure 7 | charts/fig7_source_gap_split.mm.json | millimetre check | 7900d056b14c08c24bae4201c9202bc1b3e6398e90bd19d0cc233712703d88fb |
| Figure 7 | evidence/fig7_source_gap_split.kanit.json | evidence file | fdd1a3d452d0090297fb6c6e5334905e0c08ecb5fc0640aa099d97908127658a |
| Figure 8 | charts/fig8_similarity_matrix.svg | vector drawing | 77ea45e582c14cf9762ea36425e8e3a5dae40041f1b56ad1c156ca2f862d9223 |
| Figure 8 | charts/fig8_similarity_matrix.fig.json | figure manifest | fd7b6a9bd138d934830b294af74a17c565baca51fcd9084431e1e916b9c8e0c5 |
| Figure 8 | charts/fig8_similarity_matrix.mm.json | millimetre check | 5c6709d8c43d909f5818cbb08eb067186b2b0b6c9637112d5728b1e940c16e66 |
| Figure 8 | evidence/fig8_similarity_matrix.kanit.json | evidence file | 743fec172af18b813769fa6e2aa03346a8ddf6c5176a008d3398eca40a806b12 |
| Figure 9 | charts/fig9_cells_interaction.svg | vector drawing | a23f735cdcaccc95cd49581d21d927fbae7d338fbf463689eb571a466fad5b3a |
| Figure 9 | charts/fig9_cells_interaction.fig.json | figure manifest | c1c8b33d8f22c75c14bed80d1b5f04c767c39f798857a454b05fb0a5051c977f |
| Figure 9 | charts/fig9_cells_interaction.mm.json | millimetre check | cdb8523f2c33a2a6d499defe69a2febcfe78a2dce5148b51e4c4ba12dead037a |
| Figure 9 | evidence/fig9_cells_interaction.kanit.json | evidence file | 5fb2ea96ce636b842e4f07a6bdb7d648e2c6c1733a726d5f69d1642803197fff |
| Figure 10 | charts/fig10_attack_side.svg | vector drawing | d82dccec380b0bc82e7d431ca632aa49e2b1894a9fe5f1397e3b089de7e177ef |
| Figure 10 | charts/fig10_attack_side.fig.json | figure manifest | 925fd9d550577fe4a6914e5227316bc45a1077ef57bb485910801899348e9d73 |
| Figure 10 | charts/fig10_attack_side.mm.json | millimetre check | 7cbf439b36467c71a232ac9a4ebc6725b453055efac5c6b7c98b72564ff8b0d2 |
| Figure 10 | evidence/fig10_attack_side.kanit.json | evidence file | 985de283dcb84d23a525f87ce352d21fd8cda5aa82cc7a27f2db63a602b3f286 |
| Figure 11 | charts/fig11_gradient_alignment.svg | vector drawing | 53ae6efb79a8cf66dc9e737dcd5aff16bdee5fe1a962956564dc425fdb1cdf3d |
| Figure 11 | charts/fig11_gradient_alignment.fig.json | figure manifest | c465649e4e304e81febf1b2ba724b7240688c3fd43812879ab168bb9db0c98ba |
| Figure 11 | charts/fig11_gradient_alignment.mm.json | millimetre check | b56d6c9e9a45637bdbc973e68ff15ec0324b1409034bb4e48ccc3156656c8592 |
| Figure 11 | evidence/fig11_gradient_alignment.kanit.json | evidence file | 137e477ccfe42af007d12e2a94a4d0ee881de8339c869a70d3d0fc8d6dc4c6ec |
| Figure 12 | charts/fig12_estimates_forest.svg | vector drawing | 3e3639142cc2c82d54d282c90216761f3d71ee9bd0eb715c13f542924396052f |
| Figure 12 | charts/fig12_estimates_forest.fig.json | figure manifest | d8b8058cca112d57d58637371432e153c741a0bc1bd6367f4a41d9a65c0c3790 |
| Figure 12 | charts/fig12_estimates_forest.mm.json | millimetre check | 45c29ed17213afec516e9b445c136a6b45a2a7ed8f47dd03675c0ad012918f96 |
| Figure 12 | evidence/fig12_estimates_forest.kanit.json | evidence file | 86dfcae27c245cbfeb8d9791522815cedf210f195f060e354f6571b52ed1fbdf |
| Figure 13 | charts/addendum_sigma_omega.svg | vector drawing | dfeef054882b350e7a65be427c8c51083677435a1c0789ef7deb97a7c1a7ff76 |
| Figure 13 | charts/addendum_sigma_omega.fig.json | figure manifest | 6628d0182dd9350eb4e54f6b2458dce5287a6aba0c69773f47c7f08b723e8614 |
| Figure 13 | charts/addendum_sigma_omega.mm.json | millimetre check | 9332298c6d511ff5ed9761369977788dae1f9b3c7b40d1c990d63dd0fd783014 |
| Figure 13 | evidence/addendum_sigma_omega.kanit.json | evidence file | 3ed27536a979ef541c694b9a91547a1e5de0e978f416c4ca877816a37c5f2446 |
| Figure 14 | charts/addendum_sensitivity.svg | vector drawing | a538fdf08dd1128b09ed9e29ade99df879a2383ca821e226515b2fa8b963d4be |
| Figure 14 | charts/addendum_sensitivity.fig.json | figure manifest | 385fd94362acc737fe5d086f560d7af46a7902cd641410e4612ece8af529f4ab |
| Figure 14 | charts/addendum_sensitivity.mm.json | millimetre check | f4860e9e1813484dd4f0f6fca68383d0a33b28c0b9ade6cbf746674a4dc880ad |
| Figure 14 | evidence/addendum_sensitivity.kanit.json | evidence file | c5e98c943261c3d6f7b952368298097b267aa78689de8e7c8b83477d5802ca9a |
| Figure 15 | charts/fig13_protocol_settings.svg | vector drawing | 24115fa75443e29b3a7e2c5e4bbb524e2d6bb2b25061e7a2f292a026072a4664 |
| Figure 15 | charts/fig13_protocol_settings.fig.json | figure manifest | 90d97e198d992c2719ed0c0b7f5669e744e9fef7df18b9912fc61baffa937f25 |
| Figure 15 | charts/fig13_protocol_settings.mm.json | millimetre check | 11a8bf99ea579202ba13eb4351b45c05f0cfab0aeafefcab1c8574a5376c481c |
| Figure 15 | evidence/fig13_protocol_settings.kanit.json | evidence file | d1b68647a7deb69e21c37502f18af7b29b17d75a6f371c04cb3196df0d6a02f2 |
| Figure 16 | charts/fig14_protocol_sets.svg | vector drawing | 32a74bb82bcd315a4a2b4635d62f25c706b139a03c4275da097f409b7013e38e |
| Figure 16 | charts/fig14_protocol_sets.fig.json | figure manifest | 69448bb5bf378206edac99418de1840455cbf2670301a9c064ee012036ef3a1f |
| Figure 16 | charts/fig14_protocol_sets.mm.json | millimetre check | d74497ff463115f6777dc51c4531c1ffa73b18d2d45896b6d97042a52b25b902 |
| Figure 16 | evidence/fig14_protocol_sets.kanit.json | evidence file | 160889e1ccfb94c59879a1e02e66884d6b626fc30e8b83bf04e52a3a545f08d9 |
| Figure 17 | charts/fig15_spread_clean_gap.svg | vector drawing | 09e42cfd1222e73ee230f407aa430a88001222f383812d835b4a32f261c3e265 |
| Figure 17 | charts/fig15_spread_clean_gap.fig.json | figure manifest | c1fdc8fddd6d55c539f21dde64291d87769ef336608066a356f70f1d8e486912 |
| Figure 17 | charts/fig15_spread_clean_gap.mm.json | millimetre check | b52a5292553b4d4cae30e787073b7b0b6846609c158add4fa1fe74c744ffa04e |
| Figure 17 | evidence/fig15_spread_clean_gap.kanit.json | evidence file | ce0b58da2cff7fc14789c1ad43718d564fa515f6b384c88e43fe0182c1d83837 |
| Figure 18 | charts/fig16_epsilon_sweep.svg | vector drawing | c147f304b8cd71757980ae2479c0f913efadb18c063868d3e0b26d95d7d97b7c |
| Figure 18 | charts/fig16_epsilon_sweep.fig.json | figure manifest | 4c43fec5ca69caeeefa82f097c83ae1c9c653869341642d399397d383e10f877 |
| Figure 18 | charts/fig16_epsilon_sweep.mm.json | millimetre check | bef20ff995c8ffb02256602dbcc08313c962b85040422f56f53b672a4e31ae0f |
| Figure 18 | evidence/fig16_epsilon_sweep.kanit.json | evidence file | 07ea422961aadccedd33dbd7a9f55af8720bc4122118ed1348a46c7fbd925f64 |
| Figure 19 | charts/fig17_feature_degradation.svg | vector drawing | d82f65969982c8b2b3e26117da526a25fc963b2f84d8cdf5ef6ba7d203fb7b88 |
| Figure 19 | charts/fig17_feature_degradation.fig.json | figure manifest | 09a6be9dd42dabaec66c5656512d567e5ab7db5ab695bd4e9894646e65aa8de8 |
| Figure 19 | charts/fig17_feature_degradation.mm.json | millimetre check | dd4e0d88c74e374b0dd05f333defd1e5179c5ad244e2645cb6b6a30ba830436a |
| Figure 19 | evidence/fig17_feature_degradation.kanit.json | evidence file | c56021ee67819c6123ebac88bf9745366186bb04d2e6fa4ad436129948e9c037 |

SHA256SUMS.txt lists the same digests (`sha256sum -c SHA256SUMS.txt`).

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
| Figure 1 | visio/fig1_study_overview.vsdx | Visio drawing | 773ac15343519b811e6001809fe7cd7f66da4bbd9cdcd7e036065d88f843a9b9 |
| Figure 1 | evidence/fig1_study_overview.fig.json | figure manifest | 83dff69e0b5ae41dba78319c41e4a62acfc8db27b5a58f6f89fb7e39ea2a9e13 |
| Figure 1 | evidence/fig1_study_overview.kanit.json | evidence file | a74d9654f226cbd1d0fe648b6b45559efe9b60cfef7f800d5d24da437e83a2a5 |
| Figure 2 | visio/fig2_design_recipe.vsdx | Visio drawing | 9627da7380b77273a17e2f493a4398bc38caecc944243e82a9bf48fc76564ba6 |
| Figure 2 | evidence/fig2_design_recipe.fig.json | figure manifest | 05fcaa351962484ea01d0b595e60bce7a0202456c59b28bc107b8965b6a3625f |
| Figure 2 | evidence/fig2_design_recipe.kanit.json | evidence file | c64abedddb6552ad578951177ec29d0ed001500c26d83b76629ed8b460a367cc |
| Figure 3 | visio/fig3_decomposition_schematic.vsdx | Visio drawing | e431154fa1551a613bd7e5124545c5c006cacec2961b2dc4aa504e3c6e189ffa |
| Figure 3 | evidence/fig3_decomposition_schematic.fig.json | figure manifest | 9ad8277deadd4858c47010e2a3317841134535928ab206fbc8cb5f2c39f5a391 |
| Figure 3 | evidence/fig3_decomposition_schematic.kanit.json | evidence file | 606742b7903b11cae64939193a131c33cb6112413541125331ad4222ae44c9f7 |
| Figure 4 | visio/fig4_panel_members.vsdx | Visio drawing | 32fa6bf0eae09557518732a78724e506eed9e621d6108d5e3a0fd6ab02ef1909 |
| Figure 4 | evidence/fig4_panel_members.fig.json | figure manifest | 30bd80570f42ec690ee089ebd9e6823b23ecd4ee021c52f53db58e1daaf853af |
| Figure 4 | evidence/fig4_panel_members.kanit.json | evidence file | b0f76ef5a53cc6c9461ad4efefb677a555989e3bd287fea7eca39cd91a3c8ae8 |
| Figure 5 | visio/fig5_registry_map.vsdx | Visio drawing | 03530f84a7a0db37afe691bab5dd58777e1e03c5a5b7b01a7007fc35291de1bf |
| Figure 5 | evidence/fig5_registry_map.fig.json | figure manifest | 782578f1826e2d3c212ff69f1c618e20b0284236091f68d61d02dbe2d7dc28d0 |
| Figure 5 | evidence/fig5_registry_map.kanit.json | evidence file | f9fac028f6d5f9a0cbb80a1bcfeb750c46ad0daf588618cae495b403e933a1f0 |
| Figure 6 | visio/fig6_prereg_chain.vsdx | Visio drawing | e02adaebe60c80ea8cc1ad73ff90feb2186f3a6e1cffd5442e7fef6a9a813290 |
| Figure 6 | evidence/fig6_prereg_chain.fig.json | figure manifest | 2be3a7fb5541f733ac26824f5ccafbb215070fd9decd3219d3f3077f5c67e3d8 |
| Figure 6 | evidence/fig6_prereg_chain.kanit.json | evidence file | 95df145307105cbabc403555ae4b381aee8a95df69454170d5b94389f214409c |
| Figure 7 | charts/fig7_source_gap_split.svg | vector drawing | f3c22ad067d9f35cb8890cdd2ce9ce6aba5743b17ea39eab03020cac1c50be70 |
| Figure 7 | charts/fig7_source_gap_split.fig.json | figure manifest | 0bc57926a912a6b8e80791ffbd008ca9517af1cd0f220f5cac0fb4091644e6d7 |
| Figure 7 | charts/fig7_source_gap_split.mm.json | millimetre check | c3645de73175d22c0ca196d1648f2abfabfa2d2948d17ef284497c0f207a9c2e |
| Figure 7 | evidence/fig7_source_gap_split.kanit.json | evidence file | a4fe959c33ab1c71ad1866bb0adf769c779ad237d7c8c109d3e35af8c477d487 |
| Figure 8 | charts/fig8_similarity_matrix.svg | vector drawing | 4538d4f4729ff576af63346a48fdc25be630020512b5f81385a1c3780e3cb52f |
| Figure 8 | charts/fig8_similarity_matrix.fig.json | figure manifest | 4db47fd6662a8b42166549879df904de9a277aa6115b5afb2e75e6a386171b44 |
| Figure 8 | charts/fig8_similarity_matrix.mm.json | millimetre check | 5c6709d8c43d909f5818cbb08eb067186b2b0b6c9637112d5728b1e940c16e66 |
| Figure 8 | evidence/fig8_similarity_matrix.kanit.json | evidence file | d622f7fc7fafe680e8feec484fd6ab421aa46c905f23eedb42cf67300393b2fd |
| Figure 9 | charts/fig9_cells_interaction.svg | vector drawing | be002dda08310a174225b08a39fdb87223518f8a2e21ba0acafe6c1f17c0110c |
| Figure 9 | charts/fig9_cells_interaction.fig.json | figure manifest | ff9a39faec2ed5521011cbe7f9b1eb023a10d2526064c0668a7f58885fd624c5 |
| Figure 9 | charts/fig9_cells_interaction.mm.json | millimetre check | 7747f812ada3770da393e03a78230a36a765d59dd23756ca911d4810d268fa9c |
| Figure 9 | evidence/fig9_cells_interaction.kanit.json | evidence file | 27636078a14b05d6bebce4958ce460b8fd7b86c7e085992743095c9aa8c7aff7 |
| Figure 10 | charts/fig10_attack_side.svg | vector drawing | d82dccec380b0bc82e7d431ca632aa49e2b1894a9fe5f1397e3b089de7e177ef |
| Figure 10 | charts/fig10_attack_side.fig.json | figure manifest | c4ea7a2335913090016f5dfa0dffcfb63b5903de798db38be6ef5dc2c4fe725c |
| Figure 10 | charts/fig10_attack_side.mm.json | millimetre check | 7cbf439b36467c71a232ac9a4ebc6725b453055efac5c6b7c98b72564ff8b0d2 |
| Figure 10 | evidence/fig10_attack_side.kanit.json | evidence file | 553b1003e18d29916601de59c97cc5de70cf111df5deec8dd2b772d5f1456af2 |
| Figure 11 | charts/fig11_gradient_alignment.svg | vector drawing | 53ae6efb79a8cf66dc9e737dcd5aff16bdee5fe1a962956564dc425fdb1cdf3d |
| Figure 11 | charts/fig11_gradient_alignment.fig.json | figure manifest | 4085dd021bea417c5c5910c3ad89f7d3bf335afedadd71874665cc264be7ed21 |
| Figure 11 | charts/fig11_gradient_alignment.mm.json | millimetre check | b56d6c9e9a45637bdbc973e68ff15ec0324b1409034bb4e48ccc3156656c8592 |
| Figure 11 | evidence/fig11_gradient_alignment.kanit.json | evidence file | b6e14bca8a70b72c1cc7f238b53796af0186ddc2d2a7574015087eada4c54fbb |
| Figure 12 | charts/fig12_estimates_forest.svg | vector drawing | d351a7258c1ed981b479707ee9a29fe09951c2cb50fb725fa76d648058624834 |
| Figure 12 | charts/fig12_estimates_forest.fig.json | figure manifest | 3af08b1fe2cd1cbfbe4a9ced2abedc5423943fe822186a135af7aa27c528eac5 |
| Figure 12 | charts/fig12_estimates_forest.mm.json | millimetre check | 45c29ed17213afec516e9b445c136a6b45a2a7ed8f47dd03675c0ad012918f96 |
| Figure 12 | evidence/fig12_estimates_forest.kanit.json | evidence file | 5c30091b3ff19c7aab192fab402cd8cfe1cd2fec5a65b7302b4fe5f475093c32 |
| Figure 13 | charts/addendum_sigma_omega.svg | vector drawing | 474f2006dd71acc5ef17d8e791d1247a2f85989e586c5a5134ea355a61c0eb1d |
| Figure 13 | charts/addendum_sigma_omega.fig.json | figure manifest | 3218c008af0a6a404160d79a2197b1bf92b807fc228e0c94af1ab1de3b6fee01 |
| Figure 13 | charts/addendum_sigma_omega.mm.json | millimetre check | 9332298c6d511ff5ed9761369977788dae1f9b3c7b40d1c990d63dd0fd783014 |
| Figure 13 | evidence/addendum_sigma_omega.kanit.json | evidence file | f5b1e8f0e3dc1baa9bad8f92ecbf3474aa9cff8d4d49dee25b62d6519bc9df05 |
| Figure 14 | charts/addendum_sensitivity.svg | vector drawing | cba3de68e2f3c6a0fac0fbd31cd59fdf4ce95ded56f379477a965cf001ce687b |
| Figure 14 | charts/addendum_sensitivity.fig.json | figure manifest | c84bace836ff20e98ee025d8ad4dda8b10ff57dac4e695026523e2871931918c |
| Figure 14 | charts/addendum_sensitivity.mm.json | millimetre check | f4860e9e1813484dd4f0f6fca68383d0a33b28c0b9ade6cbf746674a4dc880ad |
| Figure 14 | evidence/addendum_sensitivity.kanit.json | evidence file | b1c0b85d79f923d4276f1cb27ded0bcae157ca94a0841d2e94c33fde0fd36abd |
| Figure 15 | charts/fig13_protocol_settings.svg | vector drawing | 304eba70fe22de78cffa2af9771b9b9d6a673ae2b3e4b0a3c5aabc5d5aaac187 |
| Figure 15 | charts/fig13_protocol_settings.fig.json | figure manifest | 6d66f5a4f515a4dbbfc493aa77c155966ec691ac0b3aaf5c4cfa0868bc6d9da6 |
| Figure 15 | charts/fig13_protocol_settings.mm.json | millimetre check | ae0fd03c208607d1257e6a9e3719dcb783db1e4c9c6b76d337e1610df482f89f |
| Figure 15 | evidence/fig13_protocol_settings.kanit.json | evidence file | f962b87315896afb440ed391cba98fde5fbbe67625a2d33439fe724efea86db7 |
| Figure 16 | charts/fig14_protocol_sets.svg | vector drawing | 0a425f27a08e735aecd3827a991139b141e9a022cb5c8921013b9f3cc2645cc5 |
| Figure 16 | charts/fig14_protocol_sets.fig.json | figure manifest | 138df74829d6979a7a637e8713d20d6f950affa8a5d89670d518ec095ce8d44a |
| Figure 16 | charts/fig14_protocol_sets.mm.json | millimetre check | d74497ff463115f6777dc51c4531c1ffa73b18d2d45896b6d97042a52b25b902 |
| Figure 16 | evidence/fig14_protocol_sets.kanit.json | evidence file | 01d8294d05559a430be1bfee6e45b7c095acfabe5a9c9258e6b4ac7ed50f903e |
| Figure 17 | charts/fig15_spread_clean_gap.svg | vector drawing | 778258074abd75f148437d8375010d00dabf9a3ad9e8ffcb5ffb90133fc41697 |
| Figure 17 | charts/fig15_spread_clean_gap.fig.json | figure manifest | c074e5adacd20221352a4d5a054662c72145abb02736fba71a438b1ee8f5fcf9 |
| Figure 17 | charts/fig15_spread_clean_gap.mm.json | millimetre check | e4686f8ec6484d0f9bf7624e5a9a0bbb1eb8a6e12ca01e24d74ce6e011462bdd |
| Figure 17 | evidence/fig15_spread_clean_gap.kanit.json | evidence file | ec2110c2857862f48626b778dff3a7764ad51a1cd8c6bf5abfa60e1232abcf6c |
| Figure 18 | charts/fig16_epsilon_sweep.svg | vector drawing | c147f304b8cd71757980ae2479c0f913efadb18c063868d3e0b26d95d7d97b7c |
| Figure 18 | charts/fig16_epsilon_sweep.fig.json | figure manifest | c97bf22c3c4676054ff23bd34bd5d8a64af00ba7c983dc214ce0ebb0b9c682de |
| Figure 18 | charts/fig16_epsilon_sweep.mm.json | millimetre check | bef20ff995c8ffb02256602dbcc08313c962b85040422f56f53b672a4e31ae0f |
| Figure 18 | evidence/fig16_epsilon_sweep.kanit.json | evidence file | f1eed6a5d26e964e13078dd8ca9a7d473eef266c0ba602e7da4da7b648cd71b7 |
| Figure 19 | charts/fig17_feature_degradation.svg | vector drawing | 5852c6567dceab68f2071d70cdf0a9f1af8148af2ad78553d4e724b001590b59 |
| Figure 19 | charts/fig17_feature_degradation.fig.json | figure manifest | c38127c7ca50ecfd281b685b51fb409ee6211f9dbebc5096e1c1cbb640afe153 |
| Figure 19 | charts/fig17_feature_degradation.mm.json | millimetre check | dd4e0d88c74e374b0dd05f333defd1e5179c5ad244e2645cb6b6a30ba830436a |
| Figure 19 | evidence/fig17_feature_degradation.kanit.json | evidence file | 616728851ea22a3e01ae5d5c2d0ab381cd1eaebb42fef568a617faecad2e5687 |

SHA256SUMS.txt lists the same digests (`sha256sum -c SHA256SUMS.txt`).

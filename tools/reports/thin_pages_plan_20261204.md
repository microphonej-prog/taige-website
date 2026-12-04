# 薄页处理方案（D 层 · 90 天 0 展示且正文不足）

生成 2026-12-04 ｜ 口径：只处理 `/blog/` 文章页；拉丁语系 <900 词、中日韩 <1500 字；合并目标必须是有 ≥30 次展示的页面。

| 决策 | 页数 | 说明 |
|---|---|---|
| 合并进目标页 | 37 | 主题高度重叠，把内容并入强页，原页 301 或保留 noindex |
| noindex | 116 | 入链≤2 的孤立薄页，先 noindex 止血，观察 1 个月 |
| 观察 | 73 | 入链尚可但正文短，优先补内容/加内链，暂不删 |

## 一、合并清单（37 页）

| 薄页 | 字数 | 入链 | 合并进（展示） | 相似度 |
|---|---|---|---|---|
| /es/blog/care-label-materials.html | 647 | 21 | /es/blog/care-label-standards.html (73) | 0.5 |
| /en/blog/care-label-attachment-guide.html | 631 | 18 | /en/blog/care-label-standards.html (215) | 0.5 |
| /es/blog/care-label-attachment-guide.html | 676 | 18 | /es/blog/care-label-standards.html (73) | 0.5 |
| /es/blog/garment-packaging-guide.html | 546 | 15 | /es/blog/garment-packaging-inserts.html (40) | 0.67 |
| /es/blog/garment-packaging-ecofriendly.html | 721 | 13 | /es/blog/garment-packaging-inserts.html (40) | 0.5 |
| /es/blog/garment-packaging-for-ecommerce.html | 548 | 12 | /es/blog/garment-packaging-inserts.html (40) | 0.5 |
| /en/blog/hang-tag-artwork-guide.html | 822 | 10 | /en/blog/hang-tag-vs-sticker.html (374) | 0.5 |
| /en/blog/woven-label-artwork-guide.html | 835 | 7 | /en/blog/woven-label-types.html (104) | 0.5 |
| /es/blog/woven-label-artwork-guide.html | 883 | 7 | /es/blog/woven-label-placement-guide.html (130) | 0.5 |
| /es/blog/what-is-a-care-label.html | 658 | 5 | /es/blog/care-label-standards.html (73) | 0.67 |
| /en/blog/what-is-a-care-label.html | 725 | 5 | /en/blog/care-label-standards.html (215) | 0.67 |
| /es/blog/what-is-a-hang-tag.html | 733 | 5 | /es/blog/hang-tag-size-guide.html (294) | 0.67 |
| /en/blog/what-is-a-hang-tag.html | 743 | 5 | /en/blog/hang-tag-vs-sticker.html (374) | 0.67 |
| /fr/blog/what-is-a-hang-tag.html | 746 | 5 | /fr/blog/hang-tag-size-guide.html (582) | 0.67 |
| /en/blog/care-label-size-guide.html | 885 | 5 | /en/blog/care-label-standards.html (215) | 0.5 |
| /blog/what-is-a-care-label.html | 1231 | 5 | /blog/care-label-standards.html (604) | 0.67 |
| /ko/blog/what-is-a-care-label.html | 1380 | 5 | /ko/blog/care-label-standards.html (166) | 0.67 |
| /fr/blog/hang-tag-vs-sticker.html | 596 | 4 | /fr/blog/hang-tag-size-guide.html (582) | 0.5 |
| /es/blog/garment-packaging-for-returns.html | 666 | 2 | /es/blog/garment-packaging-inserts.html (40) | 0.5 |
| /blog/garment-packaging-for-returns.html | 1184 | 2 | /blog/garment-packaging-guide.html (32) | 0.67 |
| /ko/blog/clothing-label-compliance-vietnam.html | 1404 | 2 | /ko/blog/clothing-label-compliance-eu.html (37) | 0.75 |
| /blog/hang-tag-paper-weight-conversion-guide.html | 1494 | 2 | /blog/hang-tag-paper-types.html (135) | 0.5 |
| /es/blog/acrylic-hang-tag-guide.html | 621 | 1 | /es/blog/hang-tag-size-guide.html (294) | 0.5 |
| /en/blog/acrylic-hang-tag-guide.html | 644 | 1 | /en/blog/hang-tag-vs-sticker.html (374) | 0.5 |
| /fr/blog/acrylic-hang-tag-guide.html | 664 | 1 | /fr/blog/hang-tag-size-guide.html (582) | 0.5 |
| /es/blog/clothing-label-compliance-new-zealand.html | 839 | 1 | /es/blog/clothing-label-compliance-eu.html (66) | 0.6 |
| /en/blog/woven-label-qr-code-guide.html | 841 | 1 | /en/blog/woven-label-types.html (104) | 0.5 |
| /es/blog/woven-label-qr-code-guide.html | 841 | 1 | /es/blog/woven-label-placement-guide.html (130) | 0.5 |
| /es/blog/clothing-label-compliance-central-america.html | 888 | 1 | /es/blog/clothing-label-compliance-eu.html (66) | 0.6 |
| /blog/acrylic-hang-tag-guide.html | 974 | 1 | /blog/what-is-a-hang-tag.html (31) | 0.67 |
| /ja/blog/acrylic-hang-tag-guide.html | 1359 | 1 | /ja/blog/hang-tag-embossing-guide.html (385) | 0.5 |
| /blog/hang-tag-cord-elastic-guide.html | 1363 | 1 | /blog/what-is-a-hang-tag.html (31) | 0.5 |
| /blog/clothing-label-compliance-morocco-tunisia.html | 1395 | 1 | /blog/clothing-label-compliance-eu.html (37) | 0.6 |
| /blog/woven-label-qr-code-guide.html | 1397 | 1 | /blog/woven-label-types.html (172) | 0.5 |
| /blog/garment-folding-packaging-methods-guide.html | 1481 | 1 | /blog/garment-packaging-guide.html (32) | 0.5 |
| /blog/hang-tag-dieline-template-guide.html | 1486 | 1 | /blog/what-is-a-hang-tag.html (31) | 0.5 |
| /blog/clothing-label-compliance-central-america.html | 1487 | 1 | /blog/clothing-label-compliance-eu.html (37) | 0.6 |

## 二、noindex 清单（116 页，全部入链≤2）

| 页面 | 字数 | 入链 |
|---|---|---|
| /fr/blog/hangtag-brand-story-examples.html | 674 | 1 |
| /es/blog/silicone-gripper-tape-guide.html | 680 | 1 |
| /en/blog/garment-packaging-for-returns.html | 682 | 2 |
| /es/blog/trim-material-substitution-guide.html | 682 | 2 |
| /fr/blog/garment-packaging-for-returns.html | 711 | 2 |
| /fr/blog/trim-material-substitution-guide.html | 727 | 2 |
| /en/blog/certificate-of-origin-apparel-trims.html | 728 | 1 |
| /en/blog/silicone-gripper-tape-guide.html | 730 | 1 |
| /en/blog/trim-material-substitution-guide.html | 735 | 2 |
| /es/blog/euro-hole-retail-hang-packaging-guide.html | 738 | 1 |
| /en/blog/euro-hole-retail-hang-packaging-guide.html | 743 | 1 |
| /es/blog/certificate-of-origin-apparel-trims.html | 753 | 1 |
| /es/blog/phthalate-free-apparel-packaging.html | 755 | 1 |
| /es/blog/woven-label-loom-types-guide.html | 765 | 1 |
| /en/blog/phthalate-free-apparel-packaging.html | 773 | 1 |
| /es/blog/gs1-digital-link-2d-barcode-labels.html | 773 | 1 |
| /es/blog/ocean-bound-plastic-garment-bags-guide.html | 773 | 1 |
| /fr/blog/certificate-of-origin-apparel-trims.html | 774 | 1 |
| /es/blog/care-label-roll-direction-core-guide.html | 779 | 1 |
| /en/blog/ocean-bound-plastic-garment-bags-guide.html | 784 | 1 |
| /es/blog/hang-tag-cord-elastic-guide.html | 787 | 1 |
| /en/blog/packaging-tape-guide.html | 790 | 2 |
| /fr/blog/euro-hole-retail-hang-packaging-guide.html | 791 | 1 |
| /en/blog/gs1-digital-link-2d-barcode-labels.html | 791 | 1 |
| /es/blog/trim-sample-fee-refund-guide.html | 794 | 1 |
| /en/blog/reusable-returnable-garment-packaging.html | 795 | 1 |
| /en/blog/hang-tag-edge-painting-guide.html | 798 | 2 |
| /es/blog/packaging-tape-guide.html | 799 | 2 |
| /en/blog/trim-sample-fee-refund-guide.html | 809 | 1 |
| /fr/blog/phthalate-free-apparel-packaging.html | 810 | 1 |
| /es/blog/trim-test-report-reading-guide.html | 813 | 2 |
| /en/blog/clothing-label-compliance-morocco-tunisia.html | 817 | 1 |
| /en/blog/hang-tag-supplier-carbon-data-scope2.html | 817 | 2 |
| /es/blog/reusable-returnable-garment-packaging.html | 820 | 1 |
| /en/blog/3pl-fulfillment-packaging-spec.html | 821 | 1 |
| /en/blog/trim-test-report-reading-guide.html | 822 | 2 |
| /es/blog/3pl-fulfillment-packaging-spec.html | 824 | 1 |
| /fr/blog/garment-trim-book-guide.html | 825 | 2 |
| /fr/blog/trim-sample-fee-refund-guide.html | 827 | 1 |
| /es/blog/garment-trims-faq.html | 834 | 1 |
| /fr/blog/ocean-bound-plastic-garment-bags-guide.html | 835 | 1 |
| /en/blog/hang-tag-cord-elastic-guide.html | 838 | 1 |
| /en/blog/care-label-roll-direction-core-guide.html | 840 | 1 |
| /fr/blog/packaging-tape-guide.html | 841 | 2 |
| /es/blog/hang-tag-supplier-carbon-data-scope2.html | 841 | 2 |
| /es/blog/bagasse-paper-hang-tags-guide.html | 841 | 1 |
| /fr/blog/care-label-roll-direction-core-guide.html | 846 | 1 |
| /en/blog/bag-hardware-d-rings-swivel-hooks-guide.html | 846 | 1 |
| /en/blog/snap-fastener-press-stud-guide.html | 849 | 2 |
| /fr/blog/clothing-label-compliance-new-zealand.html | 850 | 1 |
| /fr/blog/hang-tag-cord-elastic-guide.html | 850 | 1 |
| /en/blog/pocketing-fabric-guide.html | 852 | 1 |
| /fr/blog/reusable-returnable-garment-packaging.html | 853 | 1 |
| /es/blog/pocketing-fabric-guide.html | 853 | 1 |
| /en/blog/bagasse-paper-hang-tags-guide.html | 854 | 1 |
| /en/blog/espr-unsold-stock-destruction-ban-trims.html | 854 | 1 |
| /es/blog/tech-pack-trim-spec-guide.html | 856 | 1 |
| /en/blog/carbon-neutral-packaging-bag-iso-14068.html | 864 | 1 |
| /fr/blog/trim-test-report-reading-guide.html | 865 | 2 |
| /es/blog/espr-unsold-stock-destruction-ban-trims.html | 865 | 1 |
| …其余 56 页见 CSV | | |

## 三、观察清单（73 页，前 20）

| 页面 | 字数 | 入链 |
|---|---|---|
| /fr/blog/garment-packaging-for-ecommerce.html | 550 | 12 |
| /es/blog/garment-trims-sourcing-guide.html | 603 | 15 |
| /en/blog/garment-trims-quality-inspection.html | 614 | 15 |
| /en/blog/clothing-label-children-safety.html | 620 | 13 |
| /es/blog/garment-trims-sampling-process.html | 630 | 13 |
| /fr/blog/woven-label-care-label-combo.html | 637 | 8 |
| /en/blog/garment-branding-one-stop.html | 637 | 4 |
| /fr/blog/care-label-multilingual-guide.html | 638 | 29 |
| /es/blog/trim-attachment-strength-pull-test-guide.html | 639 | 5 |
| /fr/blog/garment-trims-sampling-process.html | 649 | 13 |
| /fr/blog/paper-bag-types.html | 651 | 16 |
| /es/blog/industrial-laundry-care-label-guide.html | 657 | 3 |
| /fr/blog/industrial-laundry-care-label-guide.html | 660 | 3 |
| /fr/blog/clothing-brand-hangtag-design.html | 665 | 9 |
| /es/blog/garment-trims-quality-inspection.html | 668 | 15 |
| /en/blog/care-label-wash-durability.html | 673 | 29 |
| /es/blog/packaging-design-for-clothing-brands.html | 677 | 5 |
| /es/blog/clothing-label-children-safety.html | 683 | 13 |
| /es/blog/care-label-thermal-transfer-ribbon-guide.html | 685 | 3 |
| /fr/blog/trim-attachment-strength-pull-test-guide.html | 689 | 5 |

## 执行建议

1. **第一阶段（可逆、1 小时）**：116 页加 `<meta name="robots" content="noindex,follow">`，sitemap 移除对应条目。Google 通常 2–4 周内移出索引，期间随时可撤回。
2. **第二阶段（需人工判断）**：37 页合并——把原文有效段落搬进目标页，原 URL 做 301 到目标页（保留已有外链价值），再从各语种博客列表页删除入口。
3. **观察 73 页**不动，等核心更新后 4 周看是否恢复展示再决定。

> 注意：noindex 不减少物理页面数，只影响索引；若目标是「降低页面总量」给 Google 看，合并/删除才是根治。
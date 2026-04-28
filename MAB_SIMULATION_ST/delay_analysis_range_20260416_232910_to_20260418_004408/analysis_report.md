# Delay 汇总分析报告 (20260416_232910 ~ 20260418_004408)

## 数据覆盖
- 汇总行数: 288
- 覆盖运行批次: 32
- 算法数量: 8
- Alpha 数量: 4
- 内容类型数量: 3
- 分类数量: 4

## 关键结论
- 最优算法(加权平均 Mean_Delay 最低): MAB_Contextual (0.156796)
- 最慢算法(加权平均 Mean_Delay 最高): Popularity (0.388443)
- 最优相对最慢的延迟降幅: 59.63%

## 显著性检验
- Friedman 检验: statistic=92.0417, p=4.70897e-17, scenarios=36
- Holm 校正后显著的两两比较数: 9
- 最显著的若干算法对:
  - MAB_Contextual vs MAB_Original: holm_p=0.000510028, mean_diff=-0.117194
  - MAB_Contextual vs Popularity: holm_p=0.000510028, mean_diff=-0.148213
  - Federated_MAB_EnergyAware vs MAB_Original: holm_p=0.000510028, mean_diff=-0.109664
  - Federated_MAB_EnergyAware vs Popularity: holm_p=0.000510028, mean_diff=-0.140683
  - MAB_Contextual_EnergyAware vs MAB_Original: holm_p=0.000510028, mean_diff=-0.105710
  - MAB_Contextual_EnergyAware vs Popularity: holm_p=0.000510028, mean_diff=-0.136729
  - Enhanced_Federated_MAB_EnergyAware vs MAB_Original: holm_p=0.000510028, mean_diff=-0.102790
  - Enhanced_Federated_MAB_EnergyAware vs Popularity: holm_p=0.000510028, mean_diff=-0.133809

## 各 Alpha 最优算法
- Alpha=0.25: LRU (Weighted_Mean_Delay=0.140652)
- Alpha=0.5: LRU (Weighted_Mean_Delay=0.155503)
- Alpha=1.0: MAB_Contextual (Weighted_Mean_Delay=0.148970)
- Alpha=2.0: MAB_Contextual (Weighted_Mean_Delay=0.150623)

## 缺失文件
- 能耗统计缺失:
- results/20260416_232910/delay_analysis/energy_summary_statistics.csv
- results/20260416_233214/delay_analysis/energy_summary_statistics.csv
- results/20260417_012754/delay_analysis/energy_summary_statistics.csv
- results/20260417_013106/delay_analysis/energy_summary_statistics.csv
- results/20260417_024340/delay_analysis/energy_summary_statistics.csv
- results/20260417_045323/delay_analysis/energy_summary_statistics.csv
- results/20260417_062849/delay_analysis/energy_summary_statistics.csv
- results/20260417_063151/delay_analysis/energy_summary_statistics.csv
- results/20260417_064528/delay_analysis/energy_summary_statistics.csv
- results/20260417_064831/delay_analysis/energy_summary_statistics.csv
- results/20260417_082047/delay_analysis/energy_summary_statistics.csv
- results/20260417_082346/delay_analysis/energy_summary_statistics.csv
- results/20260417_094504/delay_analysis/energy_summary_statistics.csv
- results/20260417_111046/delay_analysis/energy_summary_statistics.csv
- results/20260417_124010/delay_analysis/energy_summary_statistics.csv
- results/20260417_124323/delay_analysis/energy_summary_statistics.csv
- results/20260417_125331/delay_analysis/energy_summary_statistics.csv
- results/20260417_125630/delay_analysis/energy_summary_statistics.csv
- results/20260417_145413/delay_analysis/energy_summary_statistics.csv
- results/20260417_145721/delay_analysis/energy_summary_statistics.csv
- results/20260417_162727/delay_analysis/energy_summary_statistics.csv
- results/20260417_175841/delay_analysis/energy_summary_statistics.csv
- results/20260417_190602/delay_analysis/energy_summary_statistics.csv
- results/20260417_190913/delay_analysis/energy_summary_statistics.csv
- results/20260417_192017/delay_analysis/energy_summary_statistics.csv
- results/20260417_192313/delay_analysis/energy_summary_statistics.csv
- results/20260417_203024/delay_analysis/energy_summary_statistics.csv
- results/20260417_203324/delay_analysis/energy_summary_statistics.csv
- results/20260417_215926/delay_analysis/energy_summary_statistics.csv
- results/20260417_232754/delay_analysis/energy_summary_statistics.csv
- results/20260418_004051/delay_analysis/energy_summary_statistics.csv
- results/20260418_004408/delay_analysis/energy_summary_statistics.csv
## 缺失文件
- 命中率文件缺失:
- results/20260416_232910/hit_ratio_analysis_*.csv
- results/20260416_233214/hit_ratio_analysis_*.csv
- results/20260417_012754/hit_ratio_analysis_*.csv
- results/20260417_013106/hit_ratio_analysis_*.csv
- results/20260417_024340/hit_ratio_analysis_*.csv
- results/20260417_045323/hit_ratio_analysis_*.csv
- results/20260417_062849/hit_ratio_analysis_*.csv
- results/20260417_063151/hit_ratio_analysis_*.csv
- results/20260417_064528/hit_ratio_analysis_*.csv
- results/20260417_064831/hit_ratio_analysis_*.csv
- results/20260417_082047/hit_ratio_analysis_*.csv
- results/20260417_082346/hit_ratio_analysis_*.csv
- results/20260417_094504/hit_ratio_analysis_*.csv
- results/20260417_111046/hit_ratio_analysis_*.csv
- results/20260417_124010/hit_ratio_analysis_*.csv
- results/20260417_124323/hit_ratio_analysis_*.csv
- results/20260417_125331/hit_ratio_analysis_*.csv
- results/20260417_125630/hit_ratio_analysis_*.csv
- results/20260417_145413/hit_ratio_analysis_*.csv
- results/20260417_145721/hit_ratio_analysis_*.csv
- results/20260417_162727/hit_ratio_analysis_*.csv
- results/20260417_175841/hit_ratio_analysis_*.csv
- results/20260417_190602/hit_ratio_analysis_*.csv
- results/20260417_190913/hit_ratio_analysis_*.csv
- results/20260417_192017/hit_ratio_analysis_*.csv
- results/20260417_192313/hit_ratio_analysis_*.csv
- results/20260417_203024/hit_ratio_analysis_*.csv
- results/20260417_203324/hit_ratio_analysis_*.csv
- results/20260417_215926/hit_ratio_analysis_*.csv
- results/20260417_232754/hit_ratio_analysis_*.csv
- results/20260418_004051/hit_ratio_analysis_*.csv
- results/20260418_004408/hit_ratio_analysis_*.csv

## 产物清单
- merged_delay_summary.csv
- stats_by_algorithm.csv
- stats_by_alpha_algorithm.csv
- stats_by_content_category_algorithm.csv
- fig1_boxplot_mean_delay_by_algorithm.png
- fig2_weighted_mean_delay_vs_alpha.png
- fig3_heatmap_content_category_algorithm.png
- fig4_average_rank_by_algorithm.png
- fig5_pairwise_significance_heatmap.png
- significance_friedman_test.csv
- significance_pairwise_wilcoxon.csv
- significance_pairwise_wilcoxon_significant.csv
- stats_by_algorithm_rank.csv
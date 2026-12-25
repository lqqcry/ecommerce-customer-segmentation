# E-Commerce Customer Segmentation Analysis

## 项目背景
基于 50,000 名电商客户的行为数据（53 个字段），分析客户忠诚等级、消费贡献、活跃状态之间的关系，识别高价值客户与流失风险群体，为差异化运营提供依据。

## 数据来源
Kaggle: E-Commerce Customer Segmentation Dataset 2026 (50,000 customers, 53 features)

## 核心发现
1. 忠诚等级与消费强相关：Diamond 客户平均总消费约 $94,660，是 Bronze（$2,936）的 32 倍；客单价中位数也从 Bronze 约 $200 提升至 Diamond 约 $700。
2. 客户类型无区分度：Consumer / Enterprise / Premium / Small Business 在总消费、购买次数、客单价上几乎一致，不能作为消费分层依据。
3. 高价值不活跃用户是最大风险与机会：High Value Inactive 有 24,268 人，占高价值群体 60% 以上，平均消费 $61,157，与活跃高价值客户接近，存在大规模召回空间。
4. 沉睡用户规模小且价值低：Dormant 1,272 人，平均消费仅 $455，与无会员等级群体重合。

## 方法
- Python (pandas, matplotlib, seaborn)
- 数据清洗：检查缺失与异常值；对缺失字段做保留标记，不强行填充
- 描述统计 + 分组聚合
- 可视化：柱状图、箱线图、双联对比图

## 图表

![Loyalty Spend](chart1_loyalty_spend.png)

![Loyalty Count](chart2_loyalty_count.png)

![Loyalty AOV](chart3_loyalty_aov.png)

![Segment Category](chart4_segment_category.png)

## 业务建议
- 优先召回 High Value Inactive 用户，设计定向权益或唤醒触达
- 重新审视会员等级体系：Diamond 人数过多，等级稀缺性和区分度不足
- 低价值/沉睡用户采用低成本自动化维护，不投入高额运营资源

  ## 项目文件说明
- `E-commerce_Customer_Segmentation_2026.csv`：原始数据集（50,000 客户，53 字段）
- `check_data.py`：数据体检脚本，输出字段列表与缺失值统计
- `analysis.py`：探索性分析，查看数值字段分布与分类字段取值频次
- `a1.py`：分组汇总分析，按客户类型、忠诚等级、活跃状态计算消费均值与人数
- `analysis_viz.py`：生成 4 张可视化图表
- `chart1~4.png`：业务图表输出

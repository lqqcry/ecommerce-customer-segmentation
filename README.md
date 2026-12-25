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
- chart1_loyalty_spend.png
- chart2_loyalty_count.png
- chart3_loyalty_aov.png
- chart4_segment_category.png

## 业务建议
- 优先召回 High Value Inactive 用户，设计定向权益或唤醒触达
- 重新审视会员等级体系：Diamond 人数过多，等级稀缺性和区分度不足
- 低价值/沉睡用户采用低成本自动化维护，不投入高额运营资源
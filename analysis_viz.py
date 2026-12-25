import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.sans-serif'] = ['Arial']

df = pd.read_csv("E-commerce_Customer_Segmentation_2026.csv")

order = ['Bronze','Silver','Gold','Platinum','Diamond']

# 图1：各忠诚等级平均总消费
plt.figure(figsize=(8,5))
sns.barplot(data=df, x='loyalty_tier', y='total_spent_usd', order=order, estimator='mean', errorbar=None)
plt.title('Average Total Spend by Loyalty Tier')
plt.xlabel('Loyalty Tier')
plt.ylabel('Average Total Spend (USD)')
plt.tight_layout()
plt.savefig('chart1_loyalty_spend.png', dpi=150)
plt.close()

# 图2：各忠诚等级客户人数
plt.figure(figsize=(8,5))
df['loyalty_tier'].value_counts().reindex(order).plot(kind='bar')
plt.title('Customer Count by Loyalty Tier')
plt.xlabel('Loyalty Tier')
plt.ylabel('Customer Count')
plt.tight_layout()
plt.savefig('chart2_loyalty_count.png', dpi=150)
plt.close()

# 图3：各忠诚等级客单价分布
plt.figure(figsize=(8,5))
sns.boxplot(data=df, x='loyalty_tier', y='avg_order_value_usd', order=order)
plt.title('Average Order Value Distribution by Loyalty Tier')
plt.xlabel('Loyalty Tier')
plt.ylabel('Average Order Value (USD)')
plt.tight_layout()
plt.savefig('chart3_loyalty_aov.png', dpi=150)
plt.close()

# 图4：segment_category 人数与均值消费
seg_stats = df.groupby('segment_category').agg(
    count=('customer_id','count'),
    avg_spent=('total_spent_usd','mean')
).reset_index()

fig, axes = plt.subplots(1,2, figsize=(14,5))
sns.barplot(data=seg_stats, x='segment_category', y='count', ax=axes[0])
axes[0].set_title('Customer Count by Segment Category')
axes[0].tick_params(axis='x', rotation=30)

sns.barplot(data=seg_stats, x='segment_category', y='avg_spent', ax=axes[1])
axes[1].set_title('Average Spend by Segment Category')
axes[1].tick_params(axis='x', rotation=30)

plt.tight_layout()
plt.savefig('chart4_segment_category.png', dpi=150)
plt.close()

print("4 charts saved.")
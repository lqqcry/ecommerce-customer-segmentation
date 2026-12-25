import pandas as pd

df = pd.read_csv("E-commerce_Customer_Segmentation_2026.csv")

# 1. 核心数值字段描述统计
num_cols = ['age', 'tenure_months', 'total_purchases', 'avg_order_value_usd', 'purchase_frequency', 'total_spent_usd']
print("=== 核心数值字段统计 ===")
print(df[num_cols].describe())

# 2. 不同客户类型（customer_segment）的消费表现
print("\n=== 按客户类型 customer_segment 汇总 ===")
print(df.groupby('customer_segment')[['total_spent_usd','total_purchases','avg_order_value_usd']].mean().round(2))

# 3. 不同忠诚等级（loyalty_tier）的消费表现
print("\n=== 按忠诚等级 loyalty_tier 汇总 ===")
print(df.groupby('loyalty_tier')[['total_spent_usd','total_purchases','avg_order_value_usd']].mean().round(2))

# 4. 活跃状态（segment_category）看分布和消费
print("\n=== 按 segment_category 汇总 ===")
print(df.groupby('segment_category')[['total_spent_usd','total_purchases']].agg(['count','mean']).round(2))
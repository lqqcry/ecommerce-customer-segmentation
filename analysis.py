import pandas as pd

df = pd.read_csv("E-commerce_Customer_Segmentation_2026.csv")

# 先看数值字段概况
num_cols = ['age', 'tenure_months', 'total_purchases', 'avg_order_value_usd', 'purchase_frequency', 'total_spent_usd']
print(df[num_cols].describe())

# 看几个关键分类字段的取值分布
for col in ['customer_segment', 'segment_category', 'loyalty_tier', 'income_bracket']:
    print(f"\n--- {col} ---")
    print(df[col].value_counts(dropna=False).head(10))
import pandas as pd

df = pd.read_csv("E-commerce_Customer_Segmentation_2026.csv")

print("数据形状:", df.shape)
print("字段数量:", len(df.columns))
print("\n所有字段:")
for i, col in enumerate(df.columns):
    print(i, col)

print("\n缺失值前20:")
print(df.isnull().sum().sort_values(ascending=False).head(20))
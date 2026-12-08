import glob
import pandas as pd

# 自動尋找專案資料夾內的 CSV 檔案
csv_files = glob.glob("*.csv")
if not csv_files:
    raise FileNotFoundError("找不到 CSV 檔案，請確認檔案已放在專案最外層資料夾。")

file_name = csv_files[0]
print(f"正在讀取檔案：{file_name}")

df = pd.read_csv(file_name)
print("所有欄位名稱：", df.columns.tolist())

# 清理單價欄位（移除可能存在的 '$' 或 ',' 並轉為浮點數）
df["Unit_Price"] = (
    df["Unit_Price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# 1. 計算每個商品的總庫存價值（庫存量 × 單價）
df["Total_Inventory_Value"] = df["Stock_Quantity"] * df["Unit_Price"]
print("\n=== 1. 每個商品的總庫存價值（前 10 筆） ===")
print(df[["Product_Name", "Stock_Quantity", "Unit_Price", "Total_Inventory_Value"]].head(10))

# 2. 找出最暢銷商品（銷售量最高者）
max_sales = df["Sales_Volume"].max()
best_sellers = df[df["Sales_Volume"] == max_sales]
print("\n=== 2. 最暢銷商品 ===")
print(best_sellers[["Product_Name", "Sales_Volume"]])

# 3. 計算 9 折後的收入（銷售量 × 單價 × 0.9）
df["Discounted_Revenue"] = df["Sales_Volume"] * df["Unit_Price"] * 0.9
print("\n=== 3. 9 折後的收入（前 10 筆） ===")
print(df[["Product_Name", "Sales_Volume", "Unit_Price", "Discounted_Revenue"]].head(10))
print(f"所有商品 9 折後總收入：{df['Discounted_Revenue'].sum():,.2f}")
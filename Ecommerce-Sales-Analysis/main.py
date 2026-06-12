import pandas as pd
import matplotlib.pyplot as plt

try:
    # Load CSV File
    df = pd.read_csv("sales_data.csv")

    print("===== FIRST 5 ROWS =====")
    print(df.head())

    print("\n===== DATA INFORMATION =====")
    print(df.info())

    print("\n===== MISSING VALUES =====")
    print(df.isnull().sum())

    # Remove Duplicates
    df = df.drop_duplicates()

    # Sales Analysis
    total_sales = df["Total_Sales"].sum()
    average_sales = df["Total_Sales"].mean()
    highest_sale = df["Total_Sales"].max()

    best_product = df.groupby("Product")["Total_Sales"].sum().idxmax()

    print("\n===== SALES REPORT =====")
    print(f"Total Sales: ₹{total_sales}")
    print(f"Average Sales: ₹{average_sales:.2f}")
    print(f"Highest Sale: ₹{highest_sale}")
    print(f"Best Selling Product: {best_product}")

    # Product Wise Sales Bar Chart
    product_sales = df.groupby("Product")["Total_Sales"].sum()

    plt.figure(figsize=(8, 5))
    product_sales.plot(kind="bar")
    plt.title("Product Wise Sales")
    plt.xlabel("Product")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("product_sales_bar.png")
    plt.show()

    # Region Wise Sales Pie Chart
    region_sales = df.groupby("Region")["Total_Sales"].sum()

    plt.figure(figsize=(7, 7))
    plt.pie(
        region_sales,
        labels=region_sales.index,
        autopct="%1.1f%%"
    )
    plt.title("Region Wise Sales Distribution")
    plt.savefig("region_sales_pie.png")
    plt.show()

    print("\nCharts Generated Successfully!")

except FileNotFoundError:
    print("Error: sales_data.csv file not found.")

except Exception as e:
    print("Error:", e)
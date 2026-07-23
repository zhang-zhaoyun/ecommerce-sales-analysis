from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "sales.csv"
IMAGE_DIR = BASE_DIR / "images"


def load_data() -> pd.DataFrame:
    """Load and prepare the sales dataset."""
    df = pd.read_csv(DATA_PATH, parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


def print_kpis(df: pd.DataFrame) -> None:
    """Print key business performance indicators."""
    total_revenue = df["revenue"].sum()
    total_profit = df["profit"].sum()
    total_orders = df["order_id"].nunique()
    avg_order_value = total_revenue / total_orders
    return_rate = df["returned"].mean()

    print("E-COMMERCE SALES KPI SUMMARY")
    print("-" * 35)
    print(f"Total revenue: ${total_revenue:,.2f}")
    print(f"Total profit: ${total_profit:,.2f}")
    print(f"Total orders: {total_orders:,}")
    print(f"Average order value: ${avg_order_value:,.2f}")
    print(f"Return rate: {return_rate:.2%}")


def create_charts(df: pd.DataFrame) -> None:
    """Create portfolio-ready business charts."""
    IMAGE_DIR.mkdir(exist_ok=True)

    monthly = df.groupby("month", as_index=False)["revenue"].sum()
    plt.figure(figsize=(10, 5))
    plt.plot(monthly["month"], monthly["revenue"], marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "monthly_revenue.png", dpi=160)
    plt.close()

    category_profit = (
        df.groupby("category", as_index=False)["profit"]
        .sum()
        .sort_values("profit")
    )
    plt.figure(figsize=(8, 5))
    plt.bar(category_profit["category"], category_profit["profit"])
    plt.title("Profit by Category")
    plt.xlabel("Category")
    plt.ylabel("Profit ($)")
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "profit_by_category.png", dpi=160)
    plt.close()

    return_rate = (
        df.groupby("sales_channel")["returned"]
        .mean()
        .mul(100)
        .sort_values()
    )
    plt.figure(figsize=(8, 5))
    plt.bar(return_rate.index, return_rate.values)
    plt.title("Return Rate by Sales Channel")
    plt.xlabel("Sales Channel")
    plt.ylabel("Return Rate (%)")
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "return_rate_by_channel.png", dpi=160)
    plt.close()


def main() -> None:
    df = load_data()
    print_kpis(df)
    create_charts(df)


if __name__ == "__main__":
    main()

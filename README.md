# E-Commerce Sales Analysis

A portfolio-ready data analytics project using **Python, SQL, pandas, and matplotlib** to evaluate one year of e-commerce sales performance.

## Business Questions

1. How did revenue and profit change over time?
2. Which categories and products generated the most profit?
3. Which regions and customer segments performed best?
4. Which sales channel had the highest return rate?
5. What actions could improve profitability and customer retention?

## Dataset

The dataset contains **1,200 order records** from January through December 2025.

Key fields include:

- Order date
- Region
- Product category
- Product
- Sales channel
- Customer segment
- Quantity
- Revenue
- Profit
- Return status

The dataset is synthetic and was created for portfolio and educational use.

## Tools Used

- Python
- pandas
- matplotlib
- SQL
- Jupyter Notebook

## Key Findings

- Total revenue: **$209,297.50**
- Total profit: **$68,175.85**
- Average order value: **$174.41**
- Most profitable category: **Home Office**
- Highest-return sales channel: **Marketplace**

## Visualizations

### Monthly Revenue

![Monthly Revenue](images/monthly_revenue.png)

### Profit by Category

![Profit by Category](images/profit_by_category.png)

### Return Rate by Sales Channel

![Return Rate by Sales Channel](images/return_rate_by_channel.png)

## Business Recommendations

1. Increase marketing and inventory support for high-profit categories.
2. Investigate fulfillment and product-quality issues in the channel with the highest return rate.
3. Use monthly demand trends to improve inventory planning.
4. Create targeted retention campaigns for returning and VIP customers.
5. Track profit margin alongside revenue so discounting does not reduce profitability.

## Project Structure

```text
ecommerce-sales-analysis/
├── data/
│   └── sales.csv
├── images/
│   ├── monthly_revenue.png
│   ├── profit_by_category.png
│   └── return_rate_by_channel.png
├── sql/
│   └── analysis.sql
├── src/
│   ├── analysis.py
│   └── ecommerce_analysis.ipynb
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## How to Run

```bash
git clone https://github.com/YOUR-USERNAME/ecommerce-sales-analysis.git
cd ecommerce-sales-analysis
pip install -r requirements.txt
python src/analysis.py
```

To use the notebook:

```bash
jupyter notebook src/ecommerce_analysis.ipynb
```

## Skills Demonstrated

- Data cleaning and transformation
- Exploratory data analysis
- KPI calculation
- SQL aggregation and window functions
- Business insight generation
- Data visualization
- Project documentation

## Zhaoyun Zhang


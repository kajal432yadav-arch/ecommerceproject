# 📊 E-commerce Sales Data Analysis & Interactive Visualization using Python, SQL & Power BI

## 📝 Project Description
Analyzed e-commerce sales data to identify customer behavior, sales trends, and business insights. Performed data cleaning, transformation, and visualization to support data-driven decision-making. Built interactive dashboards to track KPIs like revenue, top products, and customer segments.

## 🎯 Objective
- Understand sales performance
- Identify top-selling products
- Analyze customer purchasing behavior
- Improve business decision-making

## 💻 Technologies Used
- **Python** (Pandas, NumPy, Matplotlib, Seaborn)
- **SQL** (Data extraction & queries)
- **Power BI / Tableau** (Dashboard & visualization)
- **Excel** (Basic analysis & cleaning)

## 📁 Dataset
Includes the following key fields:
- Order ID
- Customer ID
- Product Name
- Category
- Price
- Quantity
- Order Date
- Region / Country

*(Dataset sourced from Kaggle: "E-commerce sales dataset")*

## 🔥 Key Features
- **Data Cleaning**: Removed null values and duplicates
- **Sales Trend Analysis**: Monthly and yearly trends
- **Top Products Analysis**: Identified best-selling items
- **Customer Segmentation**: Grouped customers by purchasing behavior
- **Revenue Analysis**: Analyzed overall and category-wise revenue
- **Region-wise Sales Performance**: Tracked sales across different locations
- **Profit & Loss Insights**: Evaluated profitability margins
- **Interactive Dashboard**: Features dynamic filters and interactive charts

## 🛠️ Steps to Build Project

**🔹 Step 1: Data Collection**
- Downloaded dataset from Kaggle/online sources.

**🔹 Step 2: Data Cleaning (Python / Excel)**
- Removed missing values
- Fixed data types
- Removed duplicates

**🔹 Step 3: Data Analysis (Python / SQL)**
- Calculated total sales
- Queried top products
- Performed customer segmentation

*Example SQL Query:*
```sql
SELECT product_name, SUM(quantity) as total_sales
FROM orders
GROUP BY product_name
ORDER BY total_sales DESC;
```

**🔹 Step 4: Visualization**
- **Using Python:** Created Bar charts, Line charts, and Pie charts.
- **Using Power BI:** Built dashboards with filters and KPI cards (Revenue, Orders).

## 📈 Dashboard Features
- Interactive filters (date, region, category)
- Sales trend graph
- Top 10 products
- Revenue breakdown
- Customer insights

## 🏆 Outcome & Results
- Identified top-performing products
- Found peak sales months
- Improved understanding of customer behavior
- Helped in business decision-making

---

## 📌 Resume Bullet Points (Copy-Paste)
- Analyzed e-commerce sales data using Python and SQL
- Performed data cleaning and preprocessing on large datasets
- Built interactive dashboards using Power BI
- Identified key insights such as top products and sales trends
- Improved data-driven decision-making through visualization

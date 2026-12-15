# 👕 Clothing Brand Sales Analytics Dashboard

### Interactive Business Intelligence & Sales Performance Analysis

An interactive sales analytics dashboard developed using **Python, Streamlit, Pandas, and Plotly** to analyze clothing brand sales data, monitor business performance, visualize sales trends, and generate actionable business insights.

---

## 📌 Project Overview

The Clothing Brand Sales Analytics Dashboard is a data analytics project designed to transform raw clothing sales data into meaningful business information through interactive visualizations and performance indicators.

The dashboard enables users to explore sales performance across different product categories, cities, customer segments, and time periods. It also includes data quality monitoring and automated business insights to support data-driven decision-making.

## 🎯 Project Objectives

- Analyze overall clothing sales performance.
- Identify high-performing product categories and products.
- Compare sales performance across different cities.
- Understand customer segment contributions.
- Track monthly sales trends.
- Identify missing and potentially incorrect data.
- Generate meaningful business insights through data analysis.

## ✨ Key Features

| Feature | Description |
|---|---|
| Sales KPI Dashboard | Displays revenue, units sold, order IDs, and profit. |
| Interactive Filters | Filter data by city, category, customer segment, and date range. |
| Category Analysis | Compare revenue across product categories. |
| City-wise Analysis | Visualize sales contributions from different cities. |
| Monthly Sales Trends | Analyze revenue patterns over time. |
| Top 10 Products | Identify products with the highest revenue. |
| Customer Segment Analysis | Compare sales across customer segments. |
| Data Quality Report | Monitor missing values, invalid discounts, and negative units. |
| Business Insights | Automatically highlight top categories, cities, and profitable products. |
| CSV Export | Download filtered sales data for further analysis. |

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard development |
| Pandas | Data cleaning and manipulation |
| Plotly | Interactive data visualizations |
| OpenPyXL | Excel file support |

## 📊 Dataset Description

The project uses a clothing brand sales dataset containing **2,500 records and 12 columns**.

The dataset includes:

- Order ID
- Customer Name
- Product Category
- Product Name
- Units Sold
- Unit Price
- Discount Percentage
- Sales Amount
- Order Date
- City
- Customer Segment
- Profit

### Data Preprocessing

The dataset was examined and processed before visualization.

Key preprocessing activities include:

- Handling missing values.
- Standardizing city names.
- Converting order dates into datetime format.
- Identifying invalid discount values.
- Detecting negative and zero unit quantities.
- Creating data quality indicators.
- Preserving questionable records for transparent reporting.

Revenue KPIs use records with positive units sold and valid discounts between 0 and 100%.

## 📁 Project Structure

```text
Clothing_Sales_Analytics_Dashboard/
│
├── app.py
├── clean_data.py
├── cleaned_clothing_sales.csv
├── requirements.txt
├── README.md
│
└── .streamlit/
    └── config.toml
```

## ⚙️ Installation and Setup

Follow these instructions to run the project locally.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Clothing_Sales_Analytics_Dashboard
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Dashboard

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 💡 Business Value

This dashboard demonstrates how data analytics can help clothing businesses:

- Understand revenue performance.
- Identify successful products and categories.
- Compare regional sales performance.
- Monitor customer segment contributions.
- Recognize sales trends.
- Improve data quality awareness.
- Make informed business decisions.

## 🚀 Future Enhancements

- Sales forecasting using Machine Learning.
- Customer segmentation using clustering.
- Advanced profitability analysis.
- Automated PDF report generation.
- Cloud deployment for public access.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming.
- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Interactive dashboard development.
- Data visualization.
- Business analytics and insight generation.
- Building and organizing a complete analytics project.

## 👨‍💻 Author

**BCA Student | Aspiring Data Analyst**

GitHub: https://github.com/keerthingowda2506

---

*Developed as an academic data analytics project to demonstrate practical skills in Python, data visualization, and business intelligence.*

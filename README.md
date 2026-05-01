# Sales Data Analysis using Matplotlib

## Overview
This project focuses on analyzing retail sales data using Python. The analysis is performed using pandas for data manipulation and matplotlib for data visualization. The goal is to understand sales distribution, trends, and top-performing products.

## Dataset
The dataset used in this study is a retail sales dataset containing information such as:
- Order Date
- Region
- Category
- Sub-Category
- Product Name
- Sales

The dataset is stored in CSV format and loaded using pandas.

## Features
The project performs the following analyses:

1. Sales by Category  
   Displays total sales for each product category using a bar chart.

2. Sales by Region  
   Shows the distribution of sales across different regions using a pie chart.

3. Monthly Sales Trend  
   Visualizes how sales change over time using a line chart.

4. Top 5 Products  
   Identifies the top 5 products based on total sales.

## Technologies Used
- Python
- pandas
- matplotlib

## Project Structure
Matplotlib_Project/
│
├── main.py
├── train(1).csv
├── charts/
│   ├── category_sales.png
│   ├── region_sales.png
│   ├── monthly_sales.png
│   └── top_products.png
├── README.md
└── .gitignore

## How to Run

Install dependencies:

pip install pandas matplotlib

Run the script:

python main.py
Output:
Charts will be displayed on screen
Charts will be saved inside the charts/ folder
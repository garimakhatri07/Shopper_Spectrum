# Shopper Spectrum – Customer Segmentation and Product Recommendations

## Project Overview

Shopper Spectrum is a data analytics and machine learning project that focuses on understanding customer purchasing behaviour and recommending relevant products based on purchase patterns.

The project uses an Online Retail dataset to identify different customer groups through RFM analysis and K-Means clustering. It also uses cosine similarity to build a product recommendation system.

The goal is to turn retail transaction data into meaningful insights that can help businesses understand their customers and improve product discovery.

## Problem Statement

Online retailers generate large amounts of transaction data, but understanding customer behaviour and identifying suitable products for recommendation can be challenging.

This project addresses two key business requirements:

- **Customer Segmentation:** Identify customer groups based on their purchasing behaviour.
- **Product Recommendations:** Suggest similar products based on customer purchase patterns.

## Project Objectives

- Clean and preprocess retail transaction data.
- Perform Exploratory Data Analysis (EDA) to understand sales trends.
- Calculate Recency, Frequency, and Monetary values for each customer.
- Segment customers using K-Means clustering.
- Build a product recommendation system using cosine similarity.
- Prepare processed datasets and model files for application development.

## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Streamlit

## Project Workflow

### 1. Data Cleaning and Preprocessing
- Handled missing values and duplicate records.
- Removed cancelled transactions.
- Removed invalid quantity and unit price values.
- Converted data types and calculated total transaction amounts.

### 2. Exploratory Data Analysis (EDA)
- Analyzed transaction volume across countries.
- Identified the best-selling products.
- Examined monthly revenue trends.
- Studied transaction revenue and customer spending distributions.

### 3. Customer Segmentation using RFM Analysis

Calculated three important customer metrics:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** How often a customer made purchases.
- **Monetary:** How much a customer spent.

Applied log transformation, feature scaling, and K-Means clustering to group customers into four segments:

- High-Value
- Regular
- Occasional
- At-Risk

### 4. Product Recommendation System

Developed a product recommendation system using:

- Customer-product purchase matrix.
- Cosine similarity to measure product similarity.
- Top 10 similar product recommendations for each product.

## Project Files

| File | Description |
|---|---|
| `Shopper_Spectrum.ipynb` | Complete data analysis and machine learning workflow |
| `online_retail_cleaned.csv` | Cleaned retail transaction dataset |
| `customer_rfm.csv` | Customer RFM metrics and segment labels |
| `product_recommendations.csv` | Precomputed product recommendations |
| `kmeans_model.pkl` | Trained K-Means model |
| `scaler.pkl` | Fitted StandardScaler |

## Key Outcomes

- Identified four customer segments based on purchasing behaviour.
- Analyzed customer spending and purchasing patterns.
- Developed a product recommendation system using cosine similarity.
- Generated reusable datasets and model files for further application development.

## Conclusion

This project demonstrates how data analytics and machine learning can be applied to real-world retail problems. By combining customer segmentation with product recommendations, Shopper Spectrum provides a structured approach to understanding customer behaviour and supporting data-driven business decisions.

## Future Scope

- Develop an interactive Streamlit dashboard.
- Enable users to explore customer segments.
- Allow users to select products and view recommendations.
- Improve the recommendation experience with additional customer behaviour insights.

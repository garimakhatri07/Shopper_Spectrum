# Shopper Spectrum – Customer Segmentation & Product Recommendations

## Project Overview

Shopper Spectrum is a retail analytics project that analyzes customer purchasing behavior using transaction data. It combines **RFM Analysis, K-Means Clustering, and product similarity-based recommendations** to generate actionable business insights.

The project also includes an interactive dashboard built using Streamlit to explore customer segments, retail performance, and product recommendations.

## Project Objectives

- Analyze retail transaction data.
- Understand customer purchasing patterns using RFM analysis.
- Segment customers using K-Means clustering.
- Identify similar products using recommendation techniques.
- Present business insights through an interactive dashboard.

## Technologies Used

- Python
- Pandas & NumPy
- Scikit-learn
- Matplotlib & Seaborn
- Plotly
- Streamlit
- Jupyter Notebook

## Project Structure

```text
Shopper-Spectrum/
│
├── Shopper_Spectrum.ipynb
├── app.py
├── customer_rfm.csv
├── product_recommendations.csv
├── requirements.txt
├── README.md
```

**Note:** The original and cleaned retail datasets are not included in this repository because of their large file sizes. Download links will be provided below.

## Dataset

The project uses the Online Retail dataset containing retail transaction information.

The dataset includes information such as:
- Invoice number
- Product code and description
- Quantity purchased
- Invoice date
- Unit price
- Customer ID
- Country

### Dataset Download Links

- **Original Dataset:**[[Insert Google Drive link for online_retail.csv](https://drive.google.com/file/d/1FrPdIwzEfeD9H5V4ddn1cglB12ce_J7Q/view?usp=sharing)]
- **Cleaned Dataset:** [[Insert Google Drive link for online_retail_cleaned.csv](https://drive.google.com/file/d/1oaXsYiSbH0umNFIDOAO_u-GFEALGi2hw/view?usp=sharing)]

Download both files and place them in the same folder as `app.py` before running the dashboard.

## Project Workflow

### 1. Data Preparation
- Loaded and explored the retail transaction dataset.
- Handled missing values and prepared the data for analysis.
- Created the cleaned retail dataset.

### 2. RFM Analysis
Applied Recency, Frequency, and Monetary analysis to understand customer purchasing behavior.

- **Recency:** How recently a customer purchased.
- **Frequency:** How often a customer purchased.
- **Monetary:** How much a customer spent.

### 3. Customer Segmentation
Used K-Means clustering to group customers based on their RFM characteristics and identify different purchasing behavior patterns.

### 4. Product Recommendations
Implemented a similarity-based product recommendation approach to identify products related to a selected item.

### 5. Interactive Dashboard
Developed a Streamlit dashboard with four sections:

- **Executive Overview:** Retail performance and business metrics.
- **Customer Intelligence:** Customer segmentation and RFM insights.
- **Product Discovery:** Similar product recommendations.
- **Project Insights:** Project methodology and technology overview.

## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/garimakhatri07/Shopper_Spectrum.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Shopper_Spectrum
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the Datasets

Download the original and cleaned CSV files using the links in the Dataset section.

Place `online_retail_cleaned.csv` in the same folder as `app.py`.

The original dataset can be kept in the same folder for notebook analysis.

Also ensure `customer_rfm.csv` and `product_recommendations.csv` are present.

### Step 5: Run the Streamlit Dashboard

```bash
streamlit run app.py
```

## Key Features

- Retail sales performance analysis.
- RFM-based customer analysis.
- K-Means customer segmentation.
- Similarity-based product recommendations.
- Interactive visualizations.
- Streamlit dashboard.



---

*Shopper Spectrum – Turning Retail Data into Customer Insights.*

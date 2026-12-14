
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Shopper Spectrum | Customer Intelligence",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #0b1020;
    color: #f4f6ff;
}

[data-testid="stSidebar"] {
    background: #111a30;
    border-right: 1px solid #263451;
}

[data-testid="stSidebar"] * {
    color: #e8edff;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 4px;
}

.subtitle {
    color: #aab6d3;
    font-size: 14px;
    margin-bottom: 25px;
}

.hero {
    background: linear-gradient(120deg, #18264a, #392b70, #174d66);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
    border: 1px solid #46547d;
}

.hero h1 {
    color: white;
    font-size: 32px;
    margin-bottom: 8px;
}

.hero p {
    color: #d8e1ff;
    font-size: 15px;
}

.metric-card {
    background: #151f38;
    border: 1px solid #2b3b5c;
    padding: 20px;
    border-radius: 15px;
    min-height: 125px;
}

.metric-label {
    color: #aab6d3;
    font-size: 13px;
}

.metric-value {
    color: #ffffff;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.section-heading {
    color: #ffffff;
    font-size: 23px;
    font-weight: 700;
    margin-top: 22px;
    margin-bottom: 15px;
}

.info-card {
    background: #151f38;
    border: 1px solid #2b3b5c;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 12px;
}

.info-card h3 {
    color: #b9a8ff;
    font-size: 17px;
}

.info-card p {
    color: #c4cde2;
    font-size: 14px;
}

.stButton > button {
    background: linear-gradient(90deg, #7256e8, #4779df);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    padding: 10px 20px;
}

.stButton > button:hover {
    border: 1px solid #b9a8ff;
    color: white;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #2b3b5c;
    border-radius: 12px;
}

hr {
    border-color: #293653;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA LOADING
# =========================================================

BASE_DIR = Path(__file__).resolve().parent


@st.cache_data
def load_data():

    sales = pd.read_csv(BASE_DIR / "online_retail_cleaned.csv")
    rfm = pd.read_csv(BASE_DIR / "customer_rfm.csv")
    recommendations = pd.read_csv(BASE_DIR / "product_recommendations.csv")

    # Restore CustomerID if it was saved as an index
    if "CustomerID" not in rfm.columns:
        unnamed = [
            col for col in rfm.columns
            if str(col).startswith("Unnamed")
        ]

        if unnamed:
            rfm = rfm.rename(
                columns={unnamed[0]: "CustomerID"}
            )

    # Validate sales columns
    required_sales = [
        "InvoiceNo",
        "Description",
        "Quantity",
        "UnitPrice",
        "CustomerID"
    ]

    missing_sales = [
        col for col in required_sales
        if col not in sales.columns
    ]

    if missing_sales:
        raise ValueError(
            f"Missing columns in online_retail_cleaned.csv: {missing_sales}"
        )

    # Validate RFM columns
    required_rfm = [
        "CustomerID",
        "Recency",
        "Frequency",
        "Monetary"
    ]

    missing_rfm = [
        col for col in required_rfm
        if col not in rfm.columns
    ]

    if missing_rfm:
        raise ValueError(
            f"Missing columns in customer_rfm.csv: {missing_rfm}"
        )

    # Validate recommendation columns
    required_recommendations = [
        "Product",
        "Recommended Product",
        "Similarity Score"
    ]

    missing_recommendations = [
        col for col in required_recommendations
        if col not in recommendations.columns
    ]

    if missing_recommendations:
        raise ValueError(
            f"Missing columns in product_recommendations.csv: {missing_recommendations}"
        )

    # Clean numeric values
    for col in ["Quantity", "UnitPrice"]:
        sales[col] = pd.to_numeric(
            sales[col], errors="coerce"
        )

    for col in ["Recency", "Frequency", "Monetary"]:
        rfm[col] = pd.to_numeric(
            rfm[col], errors="coerce"
        )

    recommendations["Similarity Score"] = pd.to_numeric(
        recommendations["Similarity Score"],
        errors="coerce"
    )

    sales["CustomerID"] = sales["CustomerID"].astype("string")
    rfm["CustomerID"] = rfm["CustomerID"].astype("string")

    sales = sales.dropna(
        subset=[
            "InvoiceNo",
            "Description",
            "Quantity",
            "UnitPrice",
            "CustomerID"
        ]
    )

    rfm = rfm.dropna(
        subset=[
            "CustomerID",
            "Recency",
            "Frequency",
            "Monetary"
        ]
    )

    recommendations = recommendations.dropna(
        subset=[
            "Product",
            "Recommended Product",
            "Similarity Score"
        ]
    )

    # Calculate sales amount
    sales["TotalAmount"] = (
        sales["Quantity"] * sales["UnitPrice"]
    )

    # Use existing segment labels if available
    if "Segment" not in rfm.columns:
        if "Cluster" in rfm.columns:
            rfm["Segment"] = (
                "Cluster " + rfm["Cluster"].astype(str)
            )
        else:
            rfm["Segment"] = "Unclassified"

    return sales, rfm, recommendations


try:
    sales, rfm, recommendations = load_data()

except Exception as e:
    st.error(f"Data loading error: {e}")
    st.info(
        "Check that all three CSV files are in the same folder as app.py "
        "and that their column names match the expected format."
    )
    st.stop()


# =========================================================
# PREPARE METRICS
# =========================================================

total_revenue = sales["TotalAmount"].sum()
total_customers = rfm["CustomerID"].nunique()
total_orders = sales["InvoiceNo"].nunique()
total_products = sales["Description"].nunique()

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

segment_counts = (
    rfm["Segment"]
    .value_counts()
    .reset_index()
)

segment_counts.columns = ["Segment", "Customers"]

top_products = (
    sales.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

revenue_by_product = (
    sales.groupby("Description")["TotalAmount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

st.sidebar.markdown("## 🛍️ Shopper Spectrum")
st.sidebar.caption("Customer Intelligence Platform")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Customer Intelligence",
        "Product Discovery",
        "Project Insights"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Project Information")
st.sidebar.caption("Customer Segmentation")
st.sidebar.caption("RFM Analysis")
st.sidebar.caption("K-Means Clustering")
st.sidebar.caption("Product Recommendations")

st.sidebar.markdown("---")
st.sidebar.caption("Built with Python & Streamlit")


# =========================================================
# REUSABLE METRIC CARD
# =========================================================

def metric_card(label, value):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# PAGE 1: EXECUTIVE OVERVIEW
# =========================================================

if page == "Executive Overview":

    st.markdown(
        '<div class="hero">'
        '<h1>Shopper Spectrum</h1>'
        '<p>Transforming retail transactions into customer intelligence.</p>'
        '<p>Understand customer behavior, identify valuable segments, '
        'and discover relevant product recommendations.</p>'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">Business Snapshot</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "Total Revenue",
            f"£{total_revenue:,.0f}"
        )

    with c2:
        metric_card(
            "Total Customers",
            f"{total_customers:,}"
        )

    with c3:
        metric_card(
            "Total Orders",
            f"{total_orders:,}"
        )

    with c4:
        metric_card(
            "Unique Products",
            f"{total_products:,}"
        )

    st.markdown(
        '<div class="section-heading">Retail Performance</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            segment_counts,
            names="Segment",
            values="Customers",
            hole=0.58,
            title="Customer Distribution"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#151f38",
            plot_bgcolor="#151f38",
            font_color="white"
        )

        st.plotly_chart(fig, width="stretch")

    with col2:

        fig = px.bar(
            revenue_by_product,
            x="TotalAmount",
            y="Description",
            orientation="h",
            title="Top 10 Products by Revenue",
            labels={
                "TotalAmount": "Revenue (£)",
                "Description": "Product"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#151f38",
            plot_bgcolor="#151f38",
            font_color="white",
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(fig, width="stretch")

    st.markdown(
        '<div class="section-heading">Key Business Metrics</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    with a:
        metric_card(
            "Average Order Value",
            f"£{average_order_value:,.2f}"
        )

    with b:
        metric_card(
            "Average Customer Monetary",
            f"£{rfm['Monetary'].mean():,.2f}"
        )

    with c:
        metric_card(
            "Average Purchase Frequency",
            f"{rfm['Frequency'].mean():.2f}"
        )


# =========================================================
# PAGE 2: CUSTOMER INTELLIGENCE
# =========================================================

elif page == "Customer Intelligence":

    st.markdown(
        '<div class="main-title">Customer Intelligence</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Explore customer behavior through RFM analysis and segmentation.'
        '</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card(
            "Customer Segments",
            f"{rfm['Segment'].nunique()}"
        )

    with c2:
        metric_card(
            "Average Recency",
            f"{rfm['Recency'].mean():.1f} days"
        )

    with c3:
        metric_card(
            "Average Frequency",
            f"{rfm['Frequency'].mean():.1f}"
        )

    st.markdown(
        '<div class="section-heading">Customer Segment Distribution</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            segment_counts,
            x="Segment",
            y="Customers",
            color="Segment",
            title="Customers by Segment",
            text="Customers"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#151f38",
            plot_bgcolor="#151f38",
            showlegend=False
        )

        st.plotly_chart(fig, width="stretch")

    with col2:

        fig = px.scatter(
            rfm,
            x="Frequency",
            y="Monetary",
            color="Segment",
            size="Monetary",
            hover_data=["CustomerID", "Recency"],
            title="Customer Value vs Purchase Frequency"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#151f38",
            plot_bgcolor="#151f38"
        )

        st.plotly_chart(fig, width="stretch")

    st.markdown(
        '<div class="section-heading">RFM Analysis</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        fig = px.histogram(
            rfm,
            x="Recency",
            color="Segment",
            title="Recency Distribution",
            nbins=30
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#151f38",
            plot_bgcolor="#151f38"
        )

        st.plotly_chart(fig, width="stretch")

    with col2:

        fig = px.histogram(
            rfm,
            x="Frequency",
            color="Segment",
            title="Frequency Distribution",
            nbins=30
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#151f38",
            plot_bgcolor="#151f38"
        )

        st.plotly_chart(fig, width="stretch")

    with col3:

        fig = px.histogram(
            rfm,
            x="Monetary",
            color="Segment",
            title="Monetary Distribution",
            nbins=30
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#151f38",
            plot_bgcolor="#151f38"
        )

        st.plotly_chart(fig, width="stretch")

    st.markdown(
        '<div class="section-heading">Customer Segment Details</div>',
        unsafe_allow_html=True
    )

    st.dataframe(
        rfm[
            [
                "CustomerID",
                "Recency",
                "Frequency",
                "Monetary",
                "Segment"
            ]
        ].sort_values(
            "Monetary",
            ascending=False
        ),
        width="stretch",
        hide_index=True
    )


# =========================================================
# PAGE 3: PRODUCT DISCOVERY
# =========================================================

elif page == "Product Discovery":

    st.markdown(
        '<div class="main-title">Product Discovery</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Discover products related to a selected item using similarity scores.'
        '</div>',
        unsafe_allow_html=True
    )

    product_list = sorted(
        recommendations["Product"].dropna().unique().tolist()
    )

    st.markdown(
        '<div class="section-heading">Find Related Products</div>',
        unsafe_allow_html=True
    )

    selected_product = st.selectbox(
        "Select a product",
        product_list,
        index=None,
        placeholder="Search or select a product..."
    )

    if st.button(
        "Discover Recommendations",
        width="stretch"
    ):

        if selected_product:

            result = recommendations[
                recommendations["Product"] == selected_product
            ].copy()

            result = result.sort_values(
                "Similarity Score",
                ascending=False
            ).head(5)

            st.session_state["recommendation_result"] = result
            st.session_state["selected_product"] = selected_product

        else:
            st.warning("Please select a product first.")

    if "recommendation_result" in st.session_state:

        result = st.session_state["recommendation_result"]

        st.markdown("---")

        st.markdown(
            f"### Selected Product: "
            f"{st.session_state['selected_product']}"
        )

        st.markdown("### Recommended Products")

        if result.empty:

            st.warning(
                "No recommendations found for this product."
            )

        else:

            max_score = result["Similarity Score"].max()

            score_divisor = 100 if max_score > 1 else 1

            for index, (_, row) in enumerate(
                result.iterrows(),
                start=1
            ):

                product_name = row["Recommended Product"]

                raw_score = float(row["Similarity Score"])

                display_score = raw_score / score_divisor

                display_percentage = display_score * 100

                with st.container(border=True):

                    col1, col2 = st.columns([4, 1])

                    with col1:

                        st.markdown(
                            f"**{index}. {product_name}**"
                        )

                        st.progress(
                            float(
                                np.clip(
                                    display_score,
                                    0,
                                    1
                                )
                            )
                        )

                    with col2:

                        st.metric(
                            "Similarity",
                            f"{display_percentage:.2f}%"
                        )

            st.markdown("---")

            st.markdown("### Recommendation Data")

            display_result = result[
                [
                    "Recommended Product",
                    "Similarity Score"
                ]
            ].copy()

            display_result["Similarity Score"] = (
                display_result["Similarity Score"]
                .apply(
                    lambda x: (
                        f"{x:.4f}"
                        if pd.notna(x)
                        else ""
                    )
                )
            )

            st.dataframe(
                display_result,
                width="stretch",
                hide_index=True
            )


# =========================================================
# PAGE 4: PROJECT INSIGHTS
# =========================================================

elif page == "Project Insights":

    st.markdown(
        '<div class="main-title">Project Insights</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Understanding the methodology and business value behind Shopper Spectrum.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="hero">
            <h1>About Shopper Spectrum</h1>
            <p>
                Shopper Spectrum is a retail analytics project designed
                to understand customer purchasing behavior and support
                data-driven business decisions.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            <div class="info-card">
                <h3>01. Data Preparation</h3>
                <p>
                    Retail transaction data is cleaned and prepared
                    for meaningful customer and product analysis.
                </p>
            </div>

            <div class="info-card">
                <h3>02. RFM Analysis</h3>
                <p>
                    Recency, Frequency and Monetary metrics are used
                    to understand customer purchasing patterns.
                </p>
            </div>

            <div class="info-card">
                <h3>03. Customer Segmentation</h3>
                <p>
                    K-Means clustering groups customers according
                    to their purchasing behavior.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            """
            <div class="info-card">
                <h3>04. Product Recommendations</h3>
                <p>
                    Similarity-based recommendations identify
                    products related to a selected product.
                </p>
            </div>

            <div class="info-card">
                <h3>05. Interactive Dashboard</h3>
                <p>
                    Streamlit and Plotly present customer insights
                    and product recommendations visually.
                </p>
            </div>

            <div class="info-card">
                <h3>06. Business Applications</h3>
                <p>
                    Insights can support customer retention,
                    targeted marketing and product discovery.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        '<div class="section-heading">Technology Stack</div>',
        unsafe_allow_html=True
    )

    tech1, tech2, tech3, tech4 = st.columns(4)

    with tech1:
        metric_card("Language", "Python")

    with tech2:
        metric_card("Analysis", "Pandas")

    with tech3:
        metric_card("Visualization", "Plotly")

    with tech4:
        metric_card("Dashboard", "Streamlit")

    st.markdown("---")

    st.markdown(
        """
        <div style="text-align:center; color:#aab6d3; padding:15px;">
            <h3 style="color:white;">Shopper Spectrum</h3>
            Customer Segmentation & Product Recommendations
        </div>
        """,
        unsafe_allow_html=True
    )

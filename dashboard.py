import streamlit as st
import plotly.express as px
# Import the data loader function from your database script
from database import get_sales_data

# 1. Page Configuration
st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("📊 Sales Analytics Dashboard")

# 2. Extract Data via Modular Script
df = get_sales_data()

if df is not None:
    # ====== INTERACTIVE SIDEBAR FILTER ======
    st.sidebar.header("Filter Options")
    categories = ["All"] + list(df["Category"].unique())
    selected_category = st.sidebar.selectbox("Select Product Category:", categories)

    if selected_category != "All":
        filtered_df = df[df["Category"] == selected_category]
    else:
        filtered_df = df
    # =========================================

    # 3. Key Financial Indicators
    total_revenue = filtered_df["Sales"].sum()
    total_qty = filtered_df["Quantity"].sum()

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Total Revenue", value=f"${total_revenue:,.2f}")
    with col2:
        st.metric(label="Total Items Sold", value=f"{total_qty:,}")

    st.markdown("---")

    # 4. Interactive Data Graphs
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.subheader("Sales Trends Over Time")
        trend_df = filtered_df.groupby("Date")["Sales"].sum().reset_index()
        fig_line = px.line(trend_df, x="Date", y="Sales", markers=True, template="plotly_white")
        st.plotly_chart(fig_line, use_container_width=True)

    with chart_col2:
        st.subheader("Sales Breakdown by Individual Product")
        product_df = filtered_df.groupby("Product")["Sales"].sum().reset_index().sort_values(by="Sales", ascending=False)
        fig_bar = px.bar(product_df, x="Sales", y="Product", orientation='h', color="Product", template="plotly_white")
        st.plotly_chart(fig_bar, use_container_width=True)

    # ====== NEW: RAW DATA INSPECTOR ACCORDION ======
    st.markdown("---")
    with st.expander("🔍 View Raw Sales Transactions"):
        st.markdown("This table updates dynamically based on the sidebar filters selected.")
        
        # Display an interactive, searchable dataframe table
        st.dataframe(
            filtered_df.sort_values(by="Date", ascending=False),
            use_container_width=True,
            hide_index=True
        )
    # ================================================

else:
    st.error("Data file not found! Check your 'data/sales_data.csv' file.")
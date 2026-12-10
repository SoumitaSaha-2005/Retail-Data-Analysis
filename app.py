
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Retail Customer Analytics",
    page_icon="📊",
    layout="wide"
)

df = pd.read_csv("Retail_Customer_Segmentation.csv")

# Sidebar
st.sidebar.title("📊 Retail Analytics")
st.sidebar.write("Customer Behaviour Analysis")
st.sidebar.divider()

st.sidebar.subheader("Project Information")
st.sidebar.write("• Python")
st.sidebar.write("• Pandas")
st.sidebar.write("• Streamlit")
st.sidebar.write("• RFM Analysis")

# Main heading
st.title("📊 Retail Customer Analytics Dashboard")
st.caption("Customer Behaviour & RFM Segmentation")

st.divider()

# Metrics
c1, c2, c3 = st.columns(3)

c1.metric("Total Customers", f"{df['CustomerID'].nunique():,}")
c2.metric("Total Clusters", df["Cluster"].nunique())
c3.metric(
    "Average Customer Monetary Value",
    f"{df['Monetary'].mean():,.2f}"
)

st.divider()

# Customer segmentation
st.subheader("👥 Customer Segmentation")

cluster_counts = df["Cluster"].value_counts().sort_index()

col1, col2 = st.columns(2)

with col1:
    st.write("Customers in Each Cluster")
    st.bar_chart(cluster_counts)

with col2:
    st.write("Cluster Distribution")
    st.dataframe(
        cluster_counts.rename("Customers"),
        use_container_width=True
    )

st.divider()

# RFM Analysis
st.subheader("📈 RFM Analysis")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("Recency")
    st.metric("Average Days", round(df["Recency"].mean(), 2))
    st.bar_chart(df["Recency"].head(20))

with col2:
    st.write("Frequency")
    st.metric("Average Purchases", round(df["Frequency"].mean(), 2))
    st.bar_chart(df["Frequency"].head(20))

with col3:
    st.write("Monetary")
    st.metric("Average Value", round(df["Monetary"].mean(), 2))
    st.bar_chart(df["Monetary"].head(20))

st.divider()

# Customer details
st.subheader("🔍 Customer Details")

clusters = sorted(df["Cluster"].unique().tolist())

selected_cluster = st.sidebar.selectbox(
    "Filter by Cluster",
    ["All"] + clusters
)

if selected_cluster == "All":
    filtered_df = df
else:
    filtered_df = df[df["Cluster"] == selected_cluster]

st.write(f"Showing {len(filtered_df):,} customers")

st.dataframe(filtered_df, use_container_width=True)

# Download
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Customer Data",
    data=csv,
    file_name="customer_data.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")

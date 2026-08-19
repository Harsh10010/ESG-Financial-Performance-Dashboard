import streamlit as st
import pandas as pd

# Page settings
st.set_page_config(
    page_title="ESG Financial Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load cleaned dataset
df = pd.read_csv("esg_cleaned_data.csv")

# Dashboard title
st.title("📊 ESG & Financial Performance Analytics Dashboard")

st.write(
    "Interactive dashboard for analysing the relationship between "
    "ESG performance and corporate financial performance."
)

# Dataset information
st.subheader("Dataset Overview")

st.write("Total number of companies:", len(df))

# Display dataset
st.dataframe(df, width="stretch")

# KPI Cards
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Companies", len(df))

with col2:
    st.metric("Average ESG Score", f"{df['ESG_Score'].mean():.2f}")

with col3:
    st.metric("Average ROA", f"{df['ROA'].mean() * 100:.2f}%")

with col4:
    st.metric("Average ROE", f"{df['ROE'].mean() * 100:.2f}%")

# Interactive Sector Filter
st.subheader("Interactive Analysis")

sector_options = ["All"] + sorted(df["Economic_Sector"].dropna().unique().tolist())

selected_sector = st.selectbox(
    "Select Economic Sector",
    sector_options
)

if selected_sector == "All":
    filtered_df = df
else:
    filtered_df = df[df["Economic_Sector"] == selected_sector]

st.write("Companies matching selection:", len(filtered_df))

st.dataframe(filtered_df, width="stretch")

# Dynamic KPI Cards
st.subheader("Filtered Key Performance Indicators")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric("Companies", len(filtered_df))

with kpi2:
    st.metric(
        "Average ESG Score",
        f"{filtered_df['ESG_Score'].mean():.2f}"
    )

with kpi3:
    st.metric(
        "Average ROA",
        f"{filtered_df['ROA'].mean() * 100:.2f}%"
    )

with kpi4:
    st.metric(
        "Average ROE",
        f"{filtered_df['ROE'].mean() * 100:.2f}%"
    )
# Top 15 Companies by ESG Score
st.subheader("Top 15 Companies by ESG Score")

chart_data = (
    filtered_df[["Company_Name", "ESG_Score"]]
    .dropna()
    .sort_values("ESG_Score", ascending=False)
    .head(15)
    .set_index("Company_Name")
)

st.bar_chart(chart_data)# ESG Score vs ROA
st.subheader("ESG Score vs Return on Assets (ROA)")

scatter_data = filtered_df[
    ["ESG_Score", "ROA"]
].dropna()

st.scatter_chart(
    scatter_data,
    x="ESG_Score",
    y="ROA"
)# ESG Score vs ROE
st.subheader("ESG Score vs Return on Equity (ROE)")

roe_scatter_data = filtered_df[
    ["ESG_Score", "ROE"]
].dropna()

st.scatter_chart(
    roe_scatter_data,
    x="ESG_Score",
    y="ROE"
)# Correlation Analysis
st.subheader("ESG and Financial Performance Correlation")

corr_esg_roa = filtered_df["ESG_Score"].corr(filtered_df["ROA"])
corr_esg_roe = filtered_df["ESG_Score"].corr(filtered_df["ROE"])

corr1, corr2 = st.columns(2)

with corr1:
    st.metric(
        "ESG–ROA Correlation",
        f"{corr_esg_roa:.3f}"
    )

with corr2:
    st.metric(
        "ESG–ROE Correlation",
        f"{corr_esg_roe:.3f}"
    )# Average ESG Score by Economic Sector
st.subheader("Average ESG Score by Economic Sector")

sector_esg = (
    df.groupby("Economic_Sector")["ESG_Score"]
    .mean()
    .dropna()
    .sort_values(ascending=False)
)

st.bar_chart(sector_esg)

# Average ROA by Economic Sector
st.subheader("Average ROA by Economic Sector")

sector_roa = (
    df.groupby("Economic_Sector")["ROA"]
    .mean()
    .dropna()
    .sort_values(ascending=False)
    * 100
)

st.bar_chart(sector_roa)

# Average ROE by Economic Sector
st.subheader("Average ROE by Economic Sector")

sector_roe = (
    df.groupby("Economic_Sector")["ROE"]
    .mean()
    .dropna()
    .sort_values(ascending=False)
    * 100
)

st.bar_chart(sector_roe)

# ESG Score vs Market Capitalisation
st.subheader("ESG Score vs Market Capitalisation")

market_scatter = filtered_df[
    ["ESG_Score", "Market_Cap_Bn"]
].dropna()

st.scatter_chart(
    market_scatter,
    x="ESG_Score",
    y="Market_Cap_Bn"
)

# ESG Score vs Total Debt
st.subheader("ESG Score vs Total Debt")

debt_scatter = filtered_df[
    ["ESG_Score", "Total_Debt_Bn"]
].dropna()

st.scatter_chart(
    debt_scatter,
    x="ESG_Score",
    y="Total_Debt_Bn"
)

# Financial Size Indicators
st.subheader("Financial Size Indicators")

fin1, fin2, fin3, fin4 = st.columns(4)

with fin1:
    st.metric(
        "Avg Market Cap",
        f"£{filtered_df['Market_Cap_Bn'].mean():.2f} Bn"
    )

with fin2:
    st.metric(
        "Avg Total Assets",
        f"£{filtered_df['Total_Assets_Bn'].mean():.2f} Bn"
    )

with fin3:
    st.metric(
        "Avg Total Debt",
        f"£{filtered_df['Total_Debt_Bn'].mean():.2f} Bn"
    )

with fin4:
    st.metric(
        "Avg Revenue",
        f"£{filtered_df['Revenue_Bn'].mean():.2f} Bn"
    )

# Remove completely blank rows
df = df.dropna(how="all")

# Remove rows without a company identifier
df = df.dropna(subset=["Identifier"])

df = df.reset_index(drop=True)

# Dashboard Insights
st.subheader("Key Analytical Insights")

esg_roa_corr = filtered_df["ESG_Score"].corr(filtered_df["ROA"])
esg_roe_corr = filtered_df["ESG_Score"].corr(filtered_df["ROE"])

st.write(
    f"""
    **Current Selection:** {selected_sector}

    - **Companies analysed:** {len(filtered_df)}
    - **Average ESG Score:** {filtered_df['ESG_Score'].mean():.2f}
    - **Average ROA:** {filtered_df['ROA'].mean() * 100:.2f}%
    - **Average ROE:** {filtered_df['ROE'].mean() * 100:.2f}%
    - **ESG–ROA correlation:** {esg_roa_corr:.3f}
    - **ESG–ROE correlation:** {esg_roe_corr:.3f}
    """
)

# Data Source and Disclaimer
st.markdown("---")

st.caption(
    "Data source: LSEG Workspace / Datastream. "
    "This dashboard is developed for academic dissertation purposes. "
    "The relationships shown are descriptive and correlational and should not "
    "be interpreted as evidence of causation."
)
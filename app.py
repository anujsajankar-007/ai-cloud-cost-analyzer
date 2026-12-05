
import streamlit as st
import pandas as pd

from ai_recommender import generate_recommendations

st.set_page_config(
    page_title="AI Cloud Cost Analyzer",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ AI Cloud Cost Analyzer")
st.caption("Cloud FinOps | AWS Cost Optimization")

st.info(
    "DEMO MODE: The current dataset contains simulated "
    "AWS expenditure, not live account billing."
)

# Load dataset
df = pd.read_csv("data/sample_costs.csv")

df["cost"] = pd.to_numeric(
    df["cost"], errors="coerce"
).fillna(0)

# Calculate metrics
total_cost = df["cost"].sum()
average_cost = df["cost"].mean()
highest_service = df.loc[
    df["cost"].idxmax(), "service"
]

# KPI section
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Monthly Cost",
    f"${total_cost:,.2f}"
)

col2.metric(
    "Average Service Cost",
    f"${average_cost:,.2f}"
)

col3.metric(
    "Highest Cost Service",
    highest_service
)

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Service-wise Cost")
    chart_data = df.sort_values(
        "cost", ascending=False
    ).set_index("service")

    st.bar_chart(chart_data["cost"])

with right:
    st.subheader("Cost Distribution")
    st.plotly_chart(
        __import__("plotly.express").express.pie(
            df,
            values="cost",
            names="service",
            hole=0.45
        ),
        width="stretch"
    )

st.divider()

# Detailed costs
st.subheader("AWS Service Cost Breakdown")

display_df = df.sort_values(
    "cost", ascending=False
)

st.dataframe(
    display_df,
    width="stretch",
    hide_index=True
)

st.divider()

# Recommendations
st.subheader("🤖 Cost Optimization Recommendations")

recommendations = generate_recommendations(
    df.to_dict(orient="records")
)

for item in recommendations:

    with st.expander(
        f'{item["priority"]} PRIORITY — {item["service"]}'
    ):
        st.write("**Finding:**", item["finding"])

        st.write(
            "**Suggested action:**",
            item["recommendation"]
        )

        st.write(
            f'**Cost:** ${item["cost"]:.2f}'
        )

        st.write(
            f'**Share:** {item["share"]:.2f}%'
        )

st.divider()

st.caption(
    "Recommendations are generated using transparent "
    "Python rules. Review actual AWS resource metrics "
    "before making infrastructure changes."
)


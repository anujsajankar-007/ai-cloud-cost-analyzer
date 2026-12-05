import streamlit as st
import pandas as pd
import plotly.express as px

from aws_cost_collector import get_aws_costs
from ai_recommender import generate_recommendations

st.set_page_config(
    page_title="AI Cloud Cost Analyzer",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ AI Cloud Cost Analyzer")
st.caption("Cloud FinOps | AWS Cost Optimization")

st.info("LIVE MODE: Data fetched from AWS Cost Explorer.")

# Fetch actual AWS billing data
with st.spinner("Fetching AWS billing data..."):
    costs = get_aws_costs()

if not costs:
    st.warning(
        "No AWS service-level billing data is available. "
        "Check Cost Explorer permissions and billing data."
    )
    st.stop()

df = pd.DataFrame(costs)

# Combine duplicate service names across billing periods
df = df.groupby(
    "service", as_index=False
).agg({
    "cost": "sum",
    "currency": "first"
})

df["cost"] = pd.to_numeric(
    df["cost"], errors="coerce"
).fillna(0)

total_cost = df["cost"].sum()
average_cost = df["cost"].mean()
highest_service = df.loc[df["cost"].idxmax(), "service"]

col1, col2, col3 = st.columns(3)

col1.metric("AWS Total Cost", f"${total_cost:,.6f}")
col2.metric("Average Service Cost", f"${average_cost:,.6f}")
col3.metric("Highest Cost Service", highest_service)

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Service-wise AWS Cost")
    chart_data = df.sort_values(
        "cost", ascending=False
    ).set_index("service")
    st.bar_chart(chart_data["cost"])

with right:
    st.subheader("Cost Distribution")
    positive_costs = df[df["cost"] > 0]

    if not positive_costs.empty:
        fig = px.pie(
            positive_costs,
            values="cost",
            names="service",
            hole=0.45
        )
        st.plotly_chart(fig, width="stretch")
    else:
        st.info("No positive service costs to display in the pie chart.")

st.divider()

st.subheader("AWS Service Cost Breakdown")

st.dataframe(
    df.sort_values("cost", ascending=False),
    width="stretch",
    hide_index=True
)

st.divider()

st.subheader("🤖 Cost Optimization Recommendations")

if total_cost > 0:
    recommendations = generate_recommendations(
        df.to_dict(orient="records")
    )

    if recommendations:
        for item in recommendations:
            with st.expander(
                f'{item["priority"]} PRIORITY — {item["service"]}'
            ):
                st.write("**Finding:**", item["finding"])
                st.write("**Suggested action:**", item["recommendation"])
                st.write(f'**Cost:** ${item["cost"]:.6f}')
                st.write(f'**Share:** {item["share"]:.2f}%')
    else:
        st.info("No optimization recommendations generated.")
else:
    st.info(
        "Current AWS spend is zero or negative. "
        "No cost-based recommendations can be generated."
    )

st.divider()

st.caption(
    "Source: AWS Cost Explorer API. "
    "Recommendations are rule-based suggestions; "
    "verify resource usage before making changes."
)


import pandas as pd


def analyze_costs(costs):

    if not costs:
        return {
            "total_cost": 0,
            "average_cost": 0,
            "highest_service": "N/A",
            "service_count": 0,
            "services": []
        }

    df = pd.DataFrame(costs)

    df["cost"] = pd.to_numeric(
        df["cost"], errors="coerce"
    ).fillna(0)

    # Combine duplicate service entries
    df = df.groupby(
        "service", as_index=False
    )["cost"].sum()

    # Ignore negative values when calculating
    # positive expenditure share
    positive_total = df["cost"].clip(lower=0).sum()

    if positive_total:
        df["percentage"] = (
            df["cost"].clip(lower=0)
            / positive_total * 100
        ).round(2)
    else:
        df["percentage"] = 0.0

    df = df.sort_values(
        "cost", ascending=False
    )

    total = float(df["cost"].sum())

    return {
        "total_cost": round(total, 2),
        "average_cost": round(total / len(df), 2),
        "highest_service": (
            df.iloc[0]["service"] if len(df) else "N/A"
        ),
        "service_count": len(df),
        "services": df.to_dict(orient="records")
    }


if __name__ == "__main__":

    demo = pd.read_csv("data/sample_costs.csv")

    result = analyze_costs(
        demo.to_dict(orient="records")
    )

    print("\n===== COST ANALYSIS =====")
    print("Total:", result["total_cost"])
    print("Average:", result["average_cost"])
    print("Highest Service:", result["highest_service"])

    print("\nService Breakdown:")

    for item in result["services"]:
        print(
            f'{item["service"]}: '
            f'${item["cost"]:.2f} '
            f'({item["percentage"]}%)'
        )

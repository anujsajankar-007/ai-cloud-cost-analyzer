
def generate_recommendations(costs):

    if not costs:
        return [{
            "service": "General",
            "priority": "LOW",
            "finding": "No cost data available.",
            "recommendation": "Connect AWS Cost Explorer or load demo data."
        }]

    # Combine duplicate service entries
    totals = {}

    for item in costs:
        service = item["service"]
        amount = float(item["cost"])
        totals[service] = totals.get(service, 0) + amount

    total_cost = sum(max(v, 0) for v in totals.values())

    if total_cost <= 0:
        return [{
            "service": "General",
            "priority": "LOW",
            "finding": "No positive expenditure detected.",
            "recommendation": "Check billing data, credits and date range."
        }]

    recommendations = []

    for service, cost in totals.items():

        if cost <= 0:
            continue

        share = (cost / total_cost) * 100
        name = service.lower()

        priority = (
            "HIGH" if share >= 35
            else "MEDIUM" if share >= 15
            else "LOW"
        )

        if "ec2" in name or "elastic compute" in name:
            finding = f"EC2 represents {share:.1f}% of total costs."
            action = (
                "Review instance utilization, right-sizing, "
                "scheduling and unattached EBS volumes."
            )

        elif "rds" in name or "relational database" in name:
            finding = f"Database services represent {share:.1f}% of costs."
            action = (
                "Review database instance sizing, storage growth, "
                "backup retention and idle database schedules."
            )

        elif "s3" in name or "simple storage" in name:
            finding = f"S3 represents {share:.1f}% of costs."
            action = (
                "Review storage classes, lifecycle policies, "
                "incomplete multipart uploads and request patterns."
            )

        elif "vpc" in name or "nat gateway" in name:
            finding = f"Networking represents {share:.1f}% of costs."
            action = (
                "Investigate NAT Gateway hours and data processing, "
                "network paths and unnecessary data transfers."
            )

        elif "data transfer" in name:
            finding = f"Data transfer represents {share:.1f}% of costs."
            action = (
                "Review cross-region traffic, internet egress "
                "and data transfer architecture."
            )

        elif "cloudwatch" in name:
            finding = f"CloudWatch represents {share:.1f}% of costs."
            action = (
                "Review log ingestion, retention periods, "
                "custom metrics and unused alarms."
            )

        elif "lambda" in name:
            finding = f"Lambda represents {share:.1f}% of costs."
            action = (
                "Review invocation volume, execution duration "
                "and memory allocation."
            )

        else:
            finding = f"{service} represents {share:.1f}% of costs."
            action = (
                "Review usage patterns, pricing and resource "
                "configuration for this service."
            )

        recommendations.append({
            "service": service,
            "cost": round(cost, 2),
            "share": round(share, 2),
            "priority": priority,
            "finding": finding,
            "recommendation": action
        })

    return sorted(
        recommendations,
        key=lambda x: x["share"],
        reverse=True
    )


if __name__ == "__main__":

    import pandas as pd

    df = pd.read_csv("data/sample_costs.csv")
    costs = df.to_dict(orient="records")

    results = generate_recommendations(costs)

    print("\n===== CLOUD COST RECOMMENDATIONS =====")

    for item in results:
        print("\nService:", item["service"])
        print("Priority:", item["priority"])
        print("Finding:", item["finding"])
        print("Recommendation:", item["recommendation"])

import boto3
from datetime import date, timedelta
from botocore.exceptions import ClientError, NoCredentialsError


def get_aws_costs(start_date=None, end_date=None):

    if end_date is None:
        end_date = date.today()

    if start_date is None:
        start_date = end_date - timedelta(days=30)

    client = boto3.client("ce", region_name="us-east-1")

    try:
        response = client.get_cost_and_usage(
            TimePeriod={
                "Start": start_date.isoformat(),
                "End": end_date.isoformat()
            },
            Granularity="MONTHLY",
            Metrics=["UnblendedCost"],
            GroupBy=[
                {"Type": "DIMENSION", "Key": "SERVICE"}
            ]
        )

        results = []

        for period in response["ResultsByTime"]:
            for group in period["Groups"]:
                service = group["Keys"][0]
                metric = group["Metrics"]["UnblendedCost"]

                results.append({
                    "service": service,
                    "cost": float(metric["Amount"]),
                    "currency": metric["Unit"]
                })

        return sorted(
            results,
            key=lambda item: item["cost"],
            reverse=True
        )

    except NoCredentialsError:
        print("AWS credentials not found.")

    except ClientError as error:
        print("AWS error:", error.response["Error"]["Message"])

    return []


if __name__ == "__main__":
    costs = get_aws_costs()

    print("\n===== AWS CLOUD COST REPORT =====")

    if costs:
        total = 0

        for item in costs:
            print(
                f'{item["service"]}: '
                f'{item["currency"]} {item["cost"]:.4f}'
            )
            total += item["cost"]

        print(f"\nTOTAL COST: {total:.4f} USD")

    else:
        print("No service-level billing data available yet.")
        print("The dashboard can use sample data for demonstration.")

# AI Cloud Cost Analyzer

An AWS cloud cost monitoring dashboard built using Python, Streamlit, Boto3, and Docker.

## Project Overview

AI Cloud Cost Analyzer fetches billing data from AWS Cost Explorer and displays service-wise cloud spending through an interactive dashboard.

## Features

- Live AWS Cost Explorer integration
- Service-wise cost breakdown
- Total and average cost metrics
- Highest-cost service identification
- Interactive charts using Plotly
- Rule-based cost optimization recommendations
- Docker-based deployment
- IAM role-based AWS authentication

## Tech Stack

- Python
- Streamlit
- Boto3
- Pandas
- Plotly
- AWS Cost Explorer
- AWS EC2
- AWS IAM
- Docker
- GitHub

## Architecture

1. AWS Cost Explorer provides billing data.
2. Boto3 retrieves cost information.
3. Python processes and aggregates service costs.
4. Streamlit displays the dashboard.
5. Docker packages the application for deployment on EC2.

## AWS Security

The application uses an EC2 IAM role with read-only Cost Explorer permissions.

No AWS access keys are required inside the application or Docker container.

## Run Locally

Clone the repository:

```bash
git clone https://github.com/anujsajankar-007/ai-cloud-cost-analyzer.git
cd ai-cloud-cost-analyzer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Docker

Build the image:

```bash
docker build -t ai-cloud-cost-analyzer .
```

Run the container:

```bash
docker run -d -p 8501:8501 --name cloud-cost-app ai-cloud-cost-analyzer
```

Open:

`http://localhost:8501`

## AWS Deployment

The application was deployed on an AWS EC2 Ubuntu instance using Docker.

AWS Cost Explorer is queried through the `us-east-1` API endpoint. The EC2 instance uses an attached IAM role for authentication.

## Important Notes

- Dashboard values come from AWS Cost Explorer when live mode is enabled.
- Actual AWS billing data may be zero or very small depending on account usage.
- Recommendations are rule-based and should be verified before making infrastructure changes.
- Cost Explorer data may have reporting delays.
- AWS resource-level utilization metrics are not currently included.

## Future Improvements

- AI-powered cost recommendations
- Budget alerts
- Cost forecasting
- Historical spending analysis
- Resource utilization monitoring

## Author

**Anuj Sajankar**

GitHub: https://github.com/anujsajankar-007

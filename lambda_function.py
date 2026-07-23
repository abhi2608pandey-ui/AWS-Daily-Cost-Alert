import boto3
import datetime

# Create AWS clients
ce = boto3.client("ce")
sns = boto3.client("sns")

# Set the spending threshold
THRESHOLD = 0.01

# Replace with your SNS Topic ARN
SNS_TOPIC_ARN = "arn:aws:sns:us-east-1:845041271182:DailyCostAlert"

def lambda_handler(event, context):

    today = datetime.date.today()
    start = today.replace(day=1)

    # Get month-to-date AWS cost
    response = ce.get_cost_and_usage(
        TimePeriod={
            "Start": str(start),
            "End": str(today)
        },
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"]
    )

    amount = float(
        response["ResultsByTime"][0]["Total"]["UnblendedCost"]["Amount"]
    )

    print(f"Current AWS Cost: ${amount:.2f}")

    # Check if threshold is exceeded
    if amount > THRESHOLD:

        message = f"""
AWS Cost Alert

Current Spend: ${amount:.2f}

Threshold: ${THRESHOLD}
"""

        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="AWS Daily Cost Alert",
            Message=message
        )

        print("Alert sent successfully!")

    else:
        print("Threshold not exceeded.")

    return {
        "statusCode": 200,
        "body": f"Current Spend = ${amount:.2f}"
    }



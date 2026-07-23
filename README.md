# Daily AWS Cost Alert Using Cost Explorer API and SNS

## Objective

Automate AWS cost monitoring using Lambda, Cost Explorer API, SNS, and EventBridge.

## Architecture

EventBridge
|
▼
Lambda
|
▼
Cost Explorer API
|
▼
SNS
|
▼
Email Alert



## AWS Services Used

* AWS Lambda
* AWS Cost Explorer API
* Amazon SNS
* Amazon EventBridge
* IAM



## Implementation Steps

1. Created SNS topic.
2. Added email subscription.
3. Created Lambda IAM role.
4. Added Cost Explorer and SNS permissions.
5. Created Lambda function using Boto3.
6. Configured EventBridge daily schedule.
7. Tested with threshold $0.01.



## Testing Result

Current AWS Cost: $5.04

Alert sent successfully.



## AWS Budgets Alternative

AWS Budgets can be used as a managed solution for simple cost alerts.

Custom Lambda is useful for:

* Slack/Teams notifications
* Per-service cost analysis
* Custom anomaly detection
* Business-specific rules


AWS Access Scripts

This repository contains scripts to list, download, and track access to files in a private AWS S3 dataset. All access is logged via CloudTrail.

Requirements

Python 3.12+

AWS account with appropriate IAM permissions

S3 bucket containing the dataset

CloudTrail configured to log S3 data events for the bucket

Setup
1. Install Dependencies

Create a virtual environment (optional but recommended):

python3 -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows


Install required packages:

pip install -r requirements.txt


Your requirements.txt should include:

boto3

2. Configure AWS Credentials

Set up your AWS credentials locally using the AWS CLI:

aws configure


You will be prompted to enter:

AWS Access Key ID

AWS Secret Access Key

Default region name (e.g., us-east-1)

Default output format (json recommended)

Alternatively, you can set environment variables:

export AWS_ACCESS_KEY_ID="your-access-key-id"
export AWS_SECRET_ACCESS_KEY="your-secret-access-key"
export AWS_DEFAULT_REGION="us-east-1"


Windows (PowerShell):

setx AWS_ACCESS_KEY_ID "your-access-key-id"
setx AWS_SECRET_ACCESS_KEY "your-secret-access-key"
setx AWS_DEFAULT_REGION "us-east-1"

3. CloudTrail Logging (Optional but recommended)

Ensure your S3 bucket has CloudTrail data events enabled:

Go to AWS CloudTrail > Trails

Select your trail or create a new one

Enable Data Events

Select S3

Choose your bucket (dataset-test-data) and check Read events (GetObject, ListObjects)

4. Running the Scripts
List Dataset Files
python list_dataset_files.py


Optionally, trigger GetObject logs for each file:

python list_dataset_files.py
# inside script: set trigger_getobject=True

Download All Dataset Files
python download_dataset_files.py


Downloads each object in dataset-test-data locally.

Each download will trigger a CloudTrail GetObject event (if logging is enabled).

Query Dataset Access Logs
python query_dataset_access_logs.py


Scans CloudTrail logs in the bucket dataset-access-logs-<account-id>

Prints user ARN, timestamp, function called, and object key for each dataset access.

Notes

Ensure your IAM user/role has permissions for S3 GetObject/ListObjects and CloudTrail LookupEvents.

CloudTrail logs may take a few minutes to appear after an access event.

The scripts assume the dataset bucket is dataset-test-data and the log bucket is dataset-access-logs-<account-id>. Update these constants in the scripts if your bucket names differ.
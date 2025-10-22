🪣 AWS Access Scripts

This repository provides utilities to list, download, and track access to files in a private AWS S3 dataset.
All access activity is logged automatically via AWS CloudTrail.

🚀 Features

List all files in your private dataset bucket

Download the entire dataset locally

Log and audit S3 access through CloudTrail

🧩 Requirements

Python 3.12 or higher

AWS account with appropriate IAM permissions

S3 bucket containing the dataset

CloudTrail configured to log S3 data events for that bucket

⚙️ Setup
1. Install Dependencies

Create and activate a virtual environment (optional but recommended):

python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows


Install dependencies:

pip install -r requirements.txt


Your requirements.txt should include:

boto3

2. Configure AWS Credentials

Use the AWS CLI to set credentials locally:

aws configure


You’ll be prompted for:

AWS Access Key ID
AWS Secret Access Key
Default region name (e.g., us-east-1)
Default output format (json recommended)


Alternatively, set environment variables directly:

macOS/Linux:

export AWS_ACCESS_KEY_ID="your-access-key-id"
export AWS_SECRET_ACCESS_KEY="your-secret-access-key"
export AWS_DEFAULT_REGION="us-east-1"


Windows (PowerShell):

setx AWS_ACCESS_KEY_ID "your-access-key-id"
setx AWS_SECRET_ACCESS_KEY "your-secret-access-key"
setx AWS_DEFAULT_REGION "us-east-1"

🧠 Usage
List Dataset Files
python list_dataset_files.py


Inside the script, you can set trigger_getobject=True to simulate object access events.

Download All Dataset Files
python download_dataset_files.py


Downloads each object in the dataset locally.

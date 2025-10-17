import boto3
from datetime import datetime, timedelta
import gzip
import json

BUCKET_NAME = "dataset-test-data"  # your dataset bucket
REGION = "us-east-1"               # change to your bucket region

# -------------------------
# Part 1: List files
# -------------------------
def list_dataset_files(bucket_name: str, prefix: str = ""):
    s3 = boto3.client("s3", region_name=REGION)
    paginator = s3.get_paginator("list_objects_v2")

    print(f"Listing files in bucket: {bucket_name}/{prefix or ''}\n")
    for page in paginator.paginate(Bucket=bucket_name, Prefix=prefix):
        for obj in page.get("Contents", []):
            print(obj["Key"], "-", round(obj["Size"] / 1024, 2), "KB")

# -------------------------
# Part 2: Fetch recent CloudTrail logs for access
# -------------------------
def fetch_bucket_access_logs(bucket_name: str, lookback_minutes: int = 60):
    ct = boto3.client("cloudtrail", region_name=REGION)
    end_time = datetime.utcnow()
    start_time = end_time - timedelta(minutes=lookback_minutes)

    print(f"\nFetching access logs for bucket '{bucket_name}' in the last {lookback_minutes} minutes...\n")

    # Lookup events
    paginator = ct.get_paginator("lookup_events")
    for page in paginator.paginate(
        LookupAttributes=[{"AttributeKey": "ResourceName", "AttributeValue": bucket_name}],
        StartTime=start_time,
        EndTime=end_time,
        MaxResults=50
    ):
        for event in page.get("Events", []):
            evt = json.loads(event["CloudTrailEvent"])
            user = evt.get("userIdentity", {}).get("arn", "Unknown")
            action = evt.get("eventName", "Unknown")
            obj_key = evt.get("requestParameters", {}).get("key", "N/A")
            timestamp = event.get("EventTime")
            print(f"{timestamp} | {user} | {action} | {obj_key}")

# -------------------------
# Main
# -------------------------
if __name__ == "__main__":
    list_dataset_files(BUCKET_NAME)
    fetch_bucket_access_logs(BUCKET_NAME)

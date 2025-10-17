# query_dataset_access_logs_readable.py
import boto3
import gzip
import json
from io import BytesIO
from datetime import datetime

LOG_BUCKET = "dataset-access-logs-494929893041"  # your CloudTrail log bucket
DATASET_BUCKET = "dataset-test-data"

s3 = boto3.client("s3")

def extract_username(arn: str) -> str:
    """
    Converts a full ARN into a simpler username.
    Example: arn:aws:iam::494929893041:user/matt -> matt
    """
    if arn and ":user/" in arn:
        return arn.split(":user/")[-1]
    return arn or "Unknown"

def query_access_logs(log_bucket: str, dataset_bucket: str):
    paginator = s3.get_paginator("list_objects_v2")
    prefix = "AWSLogs/494929893041/CloudTrail/"
    
    print(f"Scanning logs for bucket '{dataset_bucket}'...\n")
    
    for page in paginator.paginate(Bucket=log_bucket, Prefix=prefix):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            if key.endswith(".json.gz"):
                log_obj = s3.get_object(Bucket=log_bucket, Key=key)
                with gzip.GzipFile(fileobj=BytesIO(log_obj["Body"].read())) as f:
                    data = json.load(f)
                    for record in data.get("Records", []):
                        event_name = record.get("eventName")
                        s3_info = record.get("requestParameters") or {}
                        bucket_name = s3_info.get("bucketName")
                        object_key = s3_info.get("key")
                        user_arn = record.get("userIdentity", {}).get("arn")
                        timestamp = record.get("eventTime")
                        
                        if bucket_name == dataset_bucket and event_name in ["GetObject", "ListObjects", "HeadObject"]:
                            # Convert timestamp to local readable format
                            dt = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
                            readable_time = dt.strftime("%Y-%m-%d %H:%M:%S UTC")
                            # Extract readable username
                            username = extract_username(user_arn)
                            print(f"{readable_time} | {username} | {event_name} | {object_key or 'N/A'}")

if __name__ == "__main__":
    query_access_logs(LOG_BUCKET, DATASET_BUCKET)

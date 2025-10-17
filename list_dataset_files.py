# list_dataset_files.py
import boto3

def list_dataset_files(bucket_name: str, prefix: str = "", trigger_getobject: bool = False):
    s3 = boto3.client("s3")
    paginator = s3.get_paginator("list_objects_v2")

    print(f"Listing files in bucket: {bucket_name}/{prefix or ''}\n")
    for page in paginator.paginate(Bucket=bucket_name, Prefix=prefix):
        for obj in page.get("Contents", []):
            print(obj["Key"], "-", round(obj["Size"] / 1024, 2), "KB")
            
            # Optional: trigger GetObject event for logging
            if trigger_getobject:
                s3.head_object(Bucket=bucket_name, Key=obj["Key"])

if __name__ == "__main__":
    BUCKET_NAME = "dataset-test-data"  # change if different
    # Set trigger_getobject=True if you want to create a GetObject log for each file
    list_dataset_files(BUCKET_NAME, trigger_getobject=True)

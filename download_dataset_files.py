# download_dataset_files.py
import boto3
import os

def download_dataset_files(bucket_name: str, prefix: str = "", download_dir: str = "downloads", trigger_getobject: bool = True):
    """
    Downloads all files from the given S3 bucket to a local directory.

    Args:
        bucket_name (str): Name of the S3 bucket.
        prefix (str): Optional prefix to filter files.
        download_dir (str): Local directory to store downloaded files.
        trigger_getobject (bool): If True, performs a head_object to trigger S3 access logs.
    """
    s3 = boto3.client("s3")
    paginator = s3.get_paginator("list_objects_v2")

    # Ensure download directory exists
    os.makedirs(download_dir, exist_ok=True)

    print(f"Downloading files from bucket: {bucket_name}/{prefix or ''} to {download_dir}\n")

    for page in paginator.paginate(Bucket=bucket_name, Prefix=prefix):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            local_path = os.path.join(download_dir, os.path.basename(key))

            # Optional: trigger GetObject event for logging
            if trigger_getobject:
                s3.head_object(Bucket=bucket_name, Key=key)

            # Download the object
            print(f"Downloading {key} -> {local_path}")
            s3.download_file(bucket_name, key, local_path)

if __name__ == "__main__":
    BUCKET_NAME = "dataset-test-data"  # change if different
    DOWNLOAD_DIR = "dataset_files"      # local folder for downloaded files
    download_dataset_files(BUCKET_NAME, download_dir=DOWNLOAD_DIR, trigger_getobject=True)

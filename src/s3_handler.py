
import boto3
import os

# AWS S3 Configuration
BUCKET_NAME = "codealpha-data-redundancy-rajjan-2026"
REGION = "ap-south-1"

# Connect to AWS S3 using default AWS CLI credentials
s3 = boto3.client(
    "s3",
    region_name=REGION
)


def upload_file(file_path):
    filename = os.path.basename(file_path)

    try:
        # Upload file to S3
        s3.upload_file(
            file_path,
            BUCKET_NAME,
            filename
        )

        return True, f"Successfully uploaded: {filename}"

    except Exception as error:
        return False, f"Upload failed: {str(error)}"


def test_s3_connection():
    try:
        s3.head_bucket(Bucket=BUCKET_NAME)

        return True, f"Connected to S3 bucket: {BUCKET_NAME}"

    except Exception as error:
        return False, f"S3 connection failed: {str(error)}"

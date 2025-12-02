import boto3
import os
import tempfile
import shutil

def get_s3_client():
    endpoint = os.environ.get("S3_ENDPOINT")
    if endpoint:
        return boto3.client(
            "s3",
            endpoint_url=endpoint,
            aws_access_key_id="admin",
            aws_secret_access_key="admin123",
            region_name="us-east-1",
        )
    return boto3.client("s3")


def lambda_handler(event, context):
    print("Event:", event)

    src_bucket = os.environ["SOURCE_BUCKET"]
    dst_bucket = os.environ["DESTINATION_BUCKET"]

    key = event["Records"][0]["s3"]["object"]["key"]

    s3 = get_s3_client()

    # Temp files
    tmp_in = tempfile.mktemp()
    tmp_out = tempfile.mktemp()
    print("Source Bucket",src_bucket)
    # Download from MinIO
    s3.download_file(src_bucket, key, tmp_in)
    print(f"Downloaded: {tmp_in}")

    # Do your encryption here…
    shutil.copy(tmp_in, tmp_out)  # dummy

    # Upload back to MinIO
    encrypted_key = f"encrypted-{key}"
    s3.upload_file(tmp_out, dst_bucket, encrypted_key)
    print(f"Uploaded: {encrypted_key}")

    return {"status": "OK", "file": encrypted_key}

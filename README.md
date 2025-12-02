# Local AWS SAM setup for testing Lambda functions triggered by S3 events using MinIO.

This project demonstrates how to set up a local AWS SAM CLI environment to simulate AWS Lambda triggers from S3 events using MinIO as an S3-compatible storage solution. It provides an end-to-end workflow for building, testing, and invoking Lambda functions locally when objects are uploaded to an S3 bucket. This setup is ideal for developers who want to develop and test serverless event-driven applications without deploying to AWS.

The repository includes:

Local S3 bucket emulation using MinIO

AWS SAM template for the Lambda function

Sample S3 event payloads for local testing

Steps to run and test Lambda functions triggered by S3 object creation events

Example for processing PDFs uploaded to the source bucket

## Prerequisites

Before running the application, make sure you have the following installed on your machine:

- **Docker Desktop**: For running MinIO locally and any container-based services.
- **AWS SAM CLI**: For building, testing, and deploying AWS Lambda functions.
- **Git**: For cloning the repository.

## Setup Instructions

### Step 1: Install Docker Desktop
Follow the official Docker installation guide:
- [Install Docker Desktop](https://docs.docker.com/get-docker/)

### Step 2: Install AWS SAM CLI
Follow the official AWS SAM installation guide:
- [Install AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-prereqs.html)

### Step 3: Run MinIO Using Docker
MinIO is an open-source S3-compatible object storage server. We'll use MinIO to simulate AWS S3 locally.

Run the following command to start MinIO:

```bash
docker run -p 9000:9000 -p 9001:9001 \
  -e MINIO_ROOT_USER=admin \
  -e MINIO_ROOT_PASSWORD=admin123 \
  minio/minio server /data --console-address ":9001"

```
This command starts MinIO with the following configurations:
- **Access Key**: `admin`
- **Secret Key**: `admin123`
- **Console Port**: `9001` (for the MinIO web UI)
- **API Port**: `9000` (for S3 API calls)

### Step 4: Access MinIO Console
Open your browser and navigate to:
- [http://localhost:9001](http://localhost:9001)

Log in using the credentials:
- **Username**: `admin`
- **Password**: `admin123`

### Step 5: Create an S3 Bucket

After logging into the MinIO UI, create the following buckets:
- source-bucket
- destination-bucket

### Step 6: Upload a Sample PDF
Upload a sample PDF file to the `source-bucket` bucket. This will trigger the Lambda function to process the file and upload it to the `destination-bucket`.


### Step 7: Clone the Repository
Clone this repository to your local machine:

```bash
git clone https://github.com/abnishkumar/s3-event-notification-lambda.git
cd s3-event-notification-lambda
```

### Step 8: Build and Test the Lambda Function Locally
Use AWS SAM to build and Test the Lambda function:

```bash
sam build
```
Invoke the Lambda Function Locally
```bash
sam local invoke EncryptPDFFunction -e events/event.json

```


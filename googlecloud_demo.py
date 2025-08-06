import os
from dotenv import load_dotenv
from google.cloud import storage
from google.cloud import exceptions

# Load environment variables from .env file
load_dotenv()

storage_client = storage.Client()

# print(dir(storage_client))

# Create new Bucket
bucket_name = os.getenv("BUCKET_NAME")
if not bucket_name:
    raise ValueError("BUCKET_NAME environment variable is not set.")
# Check if bucket exists
try:
    bucket = storage_client.get_bucket(bucket_name)
    print(f"Bucket {bucket_name} already exists")
except exceptions.NotFound:
    print(f"Creating new bucket: {bucket_name}")
    bucket = storage_client.bucket(bucket_name)
    bucket.location = "US"  # Set the location of the bucket
    bucket = storage_client.create_bucket(bucket)
    print(f"Created bucket {bucket_name}")

# print(vars(bucket))

# Accessing a specific bucket
bucket = storage_client.bucket(bucket_name)

# Uploading a file to the bucket
def upload_to_bucket(blob_name, file_path, bucket_name):
    """Uploads a file to the bucket."""
    try:
        bucket = storage_client.get_bucket(bucket_name)
        blob = bucket.blob(blob_name)
        blob.upload_from_filename(file_path)
        print(f"File {file_path} uploaded to {blob_name}.")
        return True
    except Exception as e:
        print(f"An error occurred: {e}")
        return False

file_path = "./"  # Path to your file
if upload_to_bucket('csvinfo.txt', os.path.join(file_path, 'csvinfo.txt'), bucket_name):
    #delete the file after upload
    os.remove(os.path.join(file_path, 'csvinfo.txt'))
if upload_to_bucket('sales/sales_data', os.path.join(file_path, 'sales_data.csv'), bucket_name):
    #delete the file after upload
    os.remove(os.path.join(file_path, 'sales_data.csv'))
if upload_to_bucket('employees/employees_data', os.path.join(file_path, 'employees_data.csv'), bucket_name):
    #delete the file after upload
    os.remove(os.path.join(file_path, 'employees_data.csv'))

# Download a file from the bucket
def download_from_bucket(blob_name, file_path, bucket_name):
    """Downloads a file from the bucket."""
    try:
        bucket = storage_client.get_bucket(bucket_name)
        blob = bucket.blob(blob_name)
        blob.download_to_filename(file_path)
        print(f"File {blob_name} downloaded to {file_path}.")
        return True
    except Exception as e:
        print(f"An error occurred: {e}")
        return False

print("Downloading files...")
input()

download_from_bucket('csvinfo.txt', os.path.join(os.getcwd(), 'csvinfo.txt'), bucket_name)
download_from_bucket('sales/sales_data', os.path.join(os.getcwd(), 'sales_data.csv'), bucket_name)
download_from_bucket('employees/employees_data', os.path.join(os.getcwd(), 'employees_data.csv'), bucket_name)
import boto3
import os

s3 = boto3.client('s3')

bucket_name = "*******"              
file_path = r"C:\Users\Asus\Desktop\project_test.txt"
object_name = "project_test_boto3.txt"

try:
    s3.upload_file(file_path, bucket_name, object_name)
    print(f"Uploaded '{object_name}' to S3 bucket '{bucket_name}' successfully.")
except Exception as e:
    print("Error:", e)

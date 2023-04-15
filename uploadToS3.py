# !pip install awscli  # Install the awscli library

import boto3
from datetime import datetime
# Set AWS credentials
aws_access_key_id ="xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
aws_secret_access_key = "xxxxxxxxxxxxxxxxxxxxxxxxxxxx"
import os
directory = '/content/drive/MyDrive/audios/output/movie'
# Create an S3 client
s3 = boto3.client('s3', aws_access_key_id=aws_access_key_id, aws_secret_access_key=aws_secret_access_key)

# Call S3 to list current buckets
def getBuckets():
    response = s3.list_buckets()
    # Get a list of all bucket names from the response
    buckets = [bucket['Name'] for bucket in response['Buckets']]
    return buckets
def upload_audio_to_s3(  file_path):
    # Upload file to S3
    setIn = file_path.replace("/content/drive/MyDrive/audios/output/" ,"") 
    s3.upload_file(file_path, 'label-studio2023', setIn)
    return print(file_path)




files = os.listdir(directory)

file_paths = [os.path.join(directory, file) for file in files if os.path.isfile(os.path.join(directory, file))]

for file_path in file_paths:
  upload_audio_to_s3(  file_path=file_path)
  

# buckets = getBuckets()
# print(buckets)

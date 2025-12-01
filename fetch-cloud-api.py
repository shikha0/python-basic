import boto3
ec2 = boto3.client('s3')
responce = ec2.getbucket()
print(responce)
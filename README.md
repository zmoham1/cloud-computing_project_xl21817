# cloud-computing_project_xl21817
My project submission where I built an AWS environment using Terraform, CloudFormation for compute and database resources, and Python Boto3 scripts to interact with EC2, S3, and Lambda. Includes a basic web app on EC2, an RDS backend, an S3-triggered Lambda, and autoscaling. This repo holds all the code, templates, and diagrams used in the setup.
This project is me learning and experimenting with AWS. I built a small two-tier cloud setup using Terraform, CloudFormation, Lambda, S3, RDS, and a few Python Boto3 scripts. Everything here grew step by step as I tested things, fixed issues, and slowly made the architecture work.
What I Built

A VPC with public and private subnets

EC2 instances behind an Application Load Balancer

Auto Scaling Group with user data for web setup

RDS MySQL database in private subnets

S3 bucket that triggers a Lambda function

Python Boto3 scripts to automate AWS tasks

Deploying Terraform

terraform init
terraform plan
terraform apply

Deploying CloudFormation

aws-> CF -> Create Stack -> upload the yaml code file 

and it creates all the functions EC2, RDS, Lambda 

Test the EC2 Web Server

SSH into EC2:

ssh -i MyWindowsKeyPair.pem ec2-user@<EC2-Public-IP>


If you see the HTML message → it worked.

4. Connect EC2 to RDS

From the EC2 instance:

mysql -h <rds-endpoint> -u admin -p


Create a sample table:

CREATE TABLE messages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  message VARCHAR(255)
);


This confirms the backend database works.

5. S3 + Lambda Logging Test

Upload anything to your S3 bucket:

aws s3 cp test.txt s3://*******


Go to CloudWatch Logs → you should see Lambda events showing the uploaded file name.

6. Boto3 Scripts (Automation Fun)

Install dependencies:

pip install boto3


Then try:

Upload file to S3:

python boto3/s3_upload_proj.py


List running EC2 instances:

python boto3/instances_proj.py


Invoke Lambda:

python boto3/lambda_invoke.py


These scripts helped me interact with AWS without using the console.

7. EC2 Metadata Check

Just to play around, inside EC2:

TOKEN=$(curl -X PUT "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")

curl -H "X-aws-ec2-metadata-token: $TOKEN" \
http://169.254.169.254/latest/meta-data/instance-id


This pulls the instance’s metadata directly.

After finishing the project, I cleaned up everything to avoid charges. I deleted the CloudFormation stack, ran terraform destroy, and removed the S3 bucket, RDS instance, and leftover resources. This whole project was basically me learning AWS by building things, breaking them, fixing them, and eventually making everything work together in one architecture. It includes my Terraform scripts, CloudFormation template, Lambda code, Boto3 scripts, and the architecture diagram so the whole setup can be recreated from scratch.


Built by

Zeeshan Mohammed
mostly by experimenting, fixing errors, and figuring things out one step at a time.



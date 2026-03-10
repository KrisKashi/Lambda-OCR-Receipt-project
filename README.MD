 AWS LAMBDA OCR Receipt matcher

## What Im Building 

Serverless receipt processing system that automatically extracts tracking numbers from postal receipts and matches them against E-Commerce sales data using AWS Lambda,Rekognition and DynamoDB

## Tech Stack

-Python
-Google cloud vision API
-AWS lambda 
-Boto3 
-Regex
-AWS Rekognition 
-AWS DynamoDB


# Features

- Cost efficient,accurate and fast (Free tier compatabile with AWS / 4 second automated pipeline)
- Multiple Couriers supported (DPD,Royal Mail,Evri)
- Scalable to run bulk operations 
- Serverless 

## Version History

Stage 1 - Local file that extracts tracking data from receipts using google cloud ocr  (Supports EVRI,DPD, Royal Mail). = Complete

Stage 2 - Convert it into a lambda function that reads image from an S3 Bucket and processes/stores the OCR data we need = Complete 

Stage 3- Covert Sales data CSV into DynamoDB format and update the function so that the entire process completes from receipt image upload  = Complete 


## Next steps

- Integrate with real time  E-Commerce sales API to further automate the processs, eliminating the need to 

- Store receipt image URLS in dynamoDB so that they can be accessed as proof of postage

- Mobile integration so that image can be directly uploaded to trigger the workflow

## What I learned

### AWS Services

- Lambda event driven function

- S3 Triggers

- IAM policy management for Lambda and DynamoDB

- Rekognition Text detection API

-  Cloudwatch logging and monitoring


### Python

- Regex Pattern matching multiple variables
- Boto3 SDK for AWS
- Decimal/float conversion for JSON formatting
- CSV parsing


### Misc 
- Google cloud vision API integration 
- How to use .env to keep confidential info safe



## Technical Challenges

AWS Lambda/  Local Python compatability issue - 

Although the local script worked fine on my PC it returned errors on  AWS lambda due to using different libraries

Solutions attempted :  - Direct installl through pip, Failed due to archetecture mismatch 
                        
                        - AWS linux  Docker container, Failed due to python version difference between lambda and AWS linux

Working solution : Switch to AWS reckognition which delivers similar performance and is integrated with lambda for full compatability



OCR accuracy -

Initially opted to use pytesseract to read OCR but it could not process the data accurately enough.

Solutions: 

- Switched to Google Cloud vision/AWS reckognition 
- In the regex pattern added flexibility {A-Z\d}{2} to compensate for when letters are missread as numbers
- Split by Barcode number label for enhanced precision


IAM Permissions - 

Lambda could not access my S3 Buckets to read data 

Solution : Create inline policy which grants the lambda function access to read my S3 Bucket data 


DynamoDB : Some orders did not have a tracking number in my CSV File, this minimally affects the programme but it is good practice to have full dataset available

    Solution : Changed primary Key to Order Number in order to have a complete set of data

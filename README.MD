 AWS LAMBDA OCR Receipt matcher

 *** Work in Progress

stage 2 complete, stage 3 in progress

## What Im Building 

Program to extract tracking numbers from images of a postal receipt using Google cloud vision OCR, To then be matched against sales data from E-commerce platforms.

## Tech Stack

-Python
-Google cloud vision API
- AWS lambda 
-Boto3 
-Regex
-AWS Rekognition 


## Progress

Stage 1 - Local file that extracts tracking data from receipts using google cloud ocr  (Supports EVRI,DPD, Royal Mail). = Complete

Stage 2 - Convert it into a lambda function that reads image from an S3 Bucket and processes/stores the OCR data we need - Complete 

Stage 3- Integrate it against E-Commerce sales database in realtime 

## What I learned

- Google cloud vision API integration 
- Regex Pattern matching multiple variables
- OCR accuracy
- AWS Lambda structure
- How to use .env to keep confidential info safe
- AWS basic IAM granting permissions 


## Troubleshooting/ Issues Faced 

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
- Split by Barcode number label for enhanceed precision



IAM Permissions 

Lambda could not access my S3 Buckets to read data 

Solution : Create inline policy which grants the lambda function access to read my S3 Bucket data 


 AWS LAMBDA OCR Receipt matcher

 *** Work in Progress

stage 1 complete, stage 2 in progress

## What Im Building 

Program to extract tracking numbers from images of a postal receipt using Google cloud vision OCR, To then be matched against sales data from E-commerce platforms.

## Tech Stack

-Python
-Google cloud vision API
- AWS lambda 
-Boto3 
-Regex

## Progress

Stage 1 - Local file that extracts tracking data from receipts using google cloud ocr  (Supports EVRI,DPD, Royal Mail). = Complete

Stage 2 - Convert it into a lambda function that reads image from an S3 Bucket and processes/stores the OCR data we need (in progress) - Lamba function built but need to work on containerisation for compatability.

Stage 3- Integrate it against E-Commerce sales database in realtime 

## What I learned

- Google cloud vision API integration 
- Regex Pattern matching multiple variables
- OCR accuracy
- AWS Lambda structure
- How to use .env to keep confidential info safe



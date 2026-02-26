import json
import boto3 
import re 
import os 
from google.cloud import vision

def lambda_handler(event, context):
    bucket = event['records'][0]['s3']['bucket']['name']
    key = event['records'][0]['s3']['object']['key']

    download_path = '/tmp/receipt.png'
    s3_client = boto3.client('s3')
    s3_client.download_file(bucket, key, download_path)

    api_key = os.environ.get('GOOGLE_VISION_API_KEY')

    with open(download_path, 'rb') as image_file:
        image_bytes = image_file.read

    client = vision.ImageAnnotatorClient(
        client_options={"api_key": api_key}
    )

    image = vision.Image(content=image_bytes)
    response = client.text_detection(image=image)
    text= response.text_annotations[0].description if response.text_annotations else ""

    text = text.replace(' ', '').replace('\n', '')

    royal_mail = r'[A-Z]{2}\d{9,10}[A-Z\d]{2}'
    dpd = r'\d{14}'
    evri = r'H0[A-Z0-9]{14}'

    tracking_numbers = []
    tracking_numbers.extend(re.findall(royal_mail, text))
    tracking_numbers.extend(re.findall(dpd, text))
    tracking_numbers.extend(re.findall(evri, text))

    return{
        'statusCode': 200,
        'body': json.dumps({
            'filename': key,
            'tracking_numbers': tracking_numbers
    
        })
    }



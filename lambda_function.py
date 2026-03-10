import json
import boto3 
import re 

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    rekognition = boto3.client('rekognition')
    
    response = rekognition.detect_text(
        Image={
            'S3Object': {
                'Bucket': bucket,
                'Name': key
            }

        }
    )
       

    text = ''
    for item in response['TextDetections']:
        if item ['Type'] == 'LINE':
            text+= item['DetectedText'] + '\n'


    text = text.replace(' ', '').replace('\n', '')

    royal_mail = r'[A-Z]{2}\d{9,10}[A-Z\d]{2}'
    dpd = r'\d{14}'
    evri = r'H0[A-Z0-9]{14}'

    tracking_numbers = []
    tracking_numbers.extend(re.findall(royal_mail, text))
    tracking_numbers.extend(re.findall(dpd, text))
    tracking_numbers.extend(re.findall(evri, text))

    print(f"Found tracking numbers: {tracking_numbers}")


    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('ebay-sales')
    
    matched_sales = []
    for tracking in tracking_numbers:
        response = table.scan(
            FilterExpression='tracking_number = :tracking',
            ExpressionAttributeValues={':tracking': tracking}
        )

        if response['Items']:
            item = response['Items'][0]

            if 'sale_price' in item:
                item['sale_price'] = float(item['sale_price'])
            matched_sales.append(item)
         
    
    print(f"Matched sales: {matched_sales}")

    return {
        'statusCode': 200,
        'body': json.dumps({
            'filename': key,
            'tracking_numbers': tracking_numbers,
            'matched_sales': matched_sales
        })
    }

import csv
import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ebay-sales')

print("Connected to DynamoDB table : ebay-sales:")

with open('ebay-sales.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.reader(f)
    rows = list(reader)

print(f"Loaded {len(rows)} rows from csv")

data_rows = rows[2:]

print(f"Processing {len(data_rows)} orders...")

order_number = rows[1]

imported_count = 0

for row in data_rows:

    if len(row) < 65:
        print(f"Skipping row - only {len(row)} columns")
        continue

    order_number = row[1]
    print(f"Processing order: {order_number}")
    item_name = row[23]
    sale_price = row[27]
    sale_date = row[53]
    delivery_service = row[61]
    tracking_number = row[64]

    order_number = order_number.strip().strip('"')
    item_name = item_name.strip().strip('"')
    tracking_number = tracking_number.strip().strip('"')
    delivery_service = delivery_service.strip().strip('"')
    sale_date = sale_date.strip().strip('"')

    if not order_number:
        print("Skipping - no order number")
        continue

    sale_price = sale_price.strip().strip('"').replace('£', '')
    if sale_price:
        sale_price = Decimal(sale_price)
    else:
        sale_price = Decimal('0')

    item = {
    'order_number': order_number,
    'item_name': item_name,
    'sale_price': sale_price,
    'sale_date': sale_date
}

    if tracking_number:
        item['tracking_number'] = tracking_number

    if delivery_service:
        item['courier'] = delivery_service

    table.put_item(Item=item)
    imported_count += 1

    if imported_count % 10 == 0:
        print(f"Imported {imported_count} orders...")

print(f"\n Import Complete")
print(f"Total Orders Imported: {imported_count}")


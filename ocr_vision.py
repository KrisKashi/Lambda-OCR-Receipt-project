import re 
import os 
from dotenv import load_dotenv
from google.cloud import vision 

load_dotenv()

def extract_tracking_numbers_google(image_path):
    api_key = os.getenv("GOOGLE_VISION_API_KEY")
    print(f"API Key loaded: {api_key[:10]}..." if api_key else "No API key found!")

    with open(image_path, 'rb') as image_file:
        image_bytes = image_file.read()

        

    client = vision.ImageAnnotatorClient(
    client_options={"api_key": api_key}
        )

    image = vision.Image(content=image_bytes)
    response = client.text_detection(image=image)
    text = response.text_annotations[0].description if response.text_annotations else ""

    text = text.replace(' ', '').replace('\n', '')

    royal_mail = r'[A-Z]{2}\d{9,10}[A-Z\d]{2}'
    dpd = r'\d{14}'
    evri= r'H0[A-Z0-9]{14}'

    tracking_numbers = []
    tracking_numbers.extend(re.findall(royal_mail, text))
    tracking_numbers.extend(re.findall(dpd, text))
    tracking_numbers.extend(re.findall(evri, text))
    return tracking_numbers

if __name__ == "__main__":
    result = extract_tracking_numbers_google("test_receipt.jpg")
    print("Found Tracking Numbers:")
    print(result)

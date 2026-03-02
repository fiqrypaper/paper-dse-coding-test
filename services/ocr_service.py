from google import genai
from google.genai import types
from config.settings import API_KEY, MODEL_NAME

client = genai.Client(api_key=API_KEY)


def extract_text(file_bytes, mime_type):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[
            types.Part.from_bytes(
                data=file_bytes,
                mime_type=mime_type,
            ),
            """You are an OCR assistant that extracts data from invoice and receipt documents.
Extract all relevant information from this document and return it as a JSON object.

The JSON should have these fields (leave empty string if not found):
{
    "document_type": "invoice or receipt",
    "vendor_name": "",
    "vendor_address": "",
    "customer_name": "",
    "customer_address": "",
    "invoice_number": "",
    "date": "",
    "due_date": "",
    "items": [
        {
            "description": "",
            "quantity": 0,
            "unit_price": 0,
            "total": 0
        }
    ],
    "subtotal": 0,
    "tax": 0,
    "discount": 0,
    "total_amount": 0,
    "currency": "",
    "payment_method": "",
    "notes": ""
}
"""
        ]
    )
    return response.txt


def get_mime_type(ext):
    if ext == "pdf":
        return "application/pdf"
    elif ext == "png":
        return "image/png"
    elif ext in ["jpg", "jpeg"]:
        return "image/jpeg"
    elif ext == "webp":
        return "image/webp"
    else:
        return None

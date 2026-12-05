import re

def extract_contact_details(text):

    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    email = re.findall(email_pattern, text)

    phone = re.findall(
        r'\+?\d[\d\s\-\(\)]{7,}\d',
        text
    )

    return {
        "email": email,
        "phone": phone
    }
    
import bcrypt
import random
import string
import re
from datetime import datetime, timedelta


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())

def generate_otp(length=6) -> str:
    return ''.join(random.choices(string.digits, k=length))

def is_otp_valid(otp_created_at: str, minutes=10) -> bool:
    if not otp_created_at:
        return False
    created = datetime.fromisoformat(otp_created_at)
    return datetime.now() - created < timedelta(minutes=minutes)

def validate_email(email: str) -> bool:
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
    return bool(re.match(pattern, email))

def validate_phone(phone: str) -> bool:
    pattern = r'^\+?[1-9]\d{9,14}$'
    return bool(re.match(pattern, phone.replace(' ', '').replace('-', '')))

def validate_password(password: str):
    errors = []
    if len(password) < 8:
        errors.append("At least 8 characters")
    if not re.search(r'[A-Z]', password):
        errors.append("At least one uppercase letter")
    if not re.search(r'[0-9]', password):
        errors.append("At least one number")
    return errors

from cryptography.fernet import Fernet
import os

def get_encryption_key():
    """Load or create encryption key"""
    key_file = 'secret.key'
    if os.path.exists(key_file):
        with open(key_file, 'rb') as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(key_file, 'wb') as f:
            f.write(key)
        return key

ENCRYPTION_KEY = get_encryption_key()
cipher_suite = Fernet(ENCRYPTION_KEY)

def encrypt_data(data):
    """Encrypt string data"""
    return cipher_suite.encrypt(data.encode()).decode()

def decrypt_data(encrypted_data):
    """Decrypt encrypted string data"""
    return cipher_suite.decrypt(encrypted_data.encode()).decode()

import re
import hashlib
import requests
from typing import Tuple


def calculate_password_strength(password: str) -> Tuple[int, str, list]:
    """
    Calculate password strength score (0-100) and provide feedback
    Returns: (score, strength_label, suggestions)
    """
    score = 0
    suggestions = []
    
    # Length scoring (max 30 points)
    length = len(password)
    if length >= 16:
        score += 30
    elif length >= 12:
        score += 25
    elif length >= 8:
        score += 15
    else:
        score += 5
        suggestions.append("Use at least 12 characters")
    
    # Character variety (max 40 points)
    has_lower = bool(re.search(r'[a-z]', password))
    has_upper = bool(re.search(r'[A-Z]', password))
    has_digit = bool(re.search(r'\d', password))
    has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
    
    variety_score = sum([has_lower, has_upper, has_digit, has_special]) * 10
    score += variety_score
    
    if not has_lower:
        suggestions.append("Add lowercase letters")
    if not has_upper:
        suggestions.append("Add uppercase letters")
    if not has_digit:
        suggestions.append("Add numbers")
    if not has_special:
        suggestions.append("Add special characters (!@#$%^&*)")
    
    # Complexity patterns (max 30 points)
    # Check for common patterns
    common_patterns = [
        r'(012|123|234|345|456|567|678|789|890)',  # Sequential numbers
        r'(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk)',  # Sequential letters
        r'(.)\1{2,}',  # Repeated characters
        r'(password|admin|user|login|welcome)',  # Common words
        r'(qwerty|asdfgh|zxcvbn)',  # Keyboard patterns
    ]
    
    pattern_penalty = 0
    for pattern in common_patterns:
        if re.search(pattern, password.lower()):
            pattern_penalty += 5
            if 'sequential' not in ' '.join(suggestions).lower():
                suggestions.append("Avoid sequential or repeated patterns")
            break
    
    score -= pattern_penalty
    
    # Bonus for good length
    if length >= 20:
        score += 10
    
    # Ensure score is between 0 and 100
    score = max(0, min(100, score))
    
    # Determine strength label
    if score >= 80:
        strength_label = "Very Strong"
    elif score >= 60:
        strength_label = "Strong"
    elif score >= 40:
        strength_label = "Medium"
    elif score >= 20:
        strength_label = "Weak"
    else:
        strength_label = "Very Weak"
    
    return score, strength_label, suggestions


def generate_password(length=16, use_upper=True, use_lower=True, use_digits=True, use_special=True, exclude_ambiguous=False):
    """
    Generate a random secure password
    """
    import random
    import string
    
    chars = ''
    if use_lower:
        chars += string.ascii_lowercase
    if use_upper:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_special:
        chars += '!@#$%^&*()_+-=[]{}|;:,.<>?'
    
    if exclude_ambiguous:
        # Remove ambiguous characters
        ambiguous = 'il1Lo0O'
        chars = ''.join(c for c in chars if c not in ambiguous)
    
    if not chars:
        chars = string.ascii_letters + string.digits
    
    # Ensure at least one character from each selected type
    password = []
    if use_lower and string.ascii_lowercase in chars:
        password.append(random.choice(string.ascii_lowercase))
    if use_upper and string.ascii_uppercase in chars:
        password.append(random.choice(string.ascii_uppercase))
    if use_digits and string.digits in chars:
        password.append(random.choice(string.digits))
    if use_special:
        password.append(random.choice('!@#$%^&*()_+-=[]{}|;:,.<>?'))
    
    # Fill the rest randomly
    remaining_length = length - len(password)
    password.extend(random.choice(chars) for _ in range(remaining_length))
    
    # Shuffle to avoid predictable patterns
    random.shuffle(password)
    
    return ''.join(password)


def check_password_breach(password: str) -> Tuple[bool, int]:
    """
    Check if password has been breached using Have I Been Pwned API
    Uses k-anonymity model - only sends first 5 chars of SHA-1 hash
    Returns: (is_breached, breach_count)
    """
    try:
        # Create SHA-1 hash of password
        sha1_hash = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
        prefix = sha1_hash[:5]
        suffix = sha1_hash[5:]
        
        # Query HIBP API with first 5 characters
        url = f'https://api.pwnedpasswords.com/range/{prefix}'
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            # Check if our hash suffix is in the response
            hashes = response.text.split('\r\n')
            for hash_line in hashes:
                hash_suffix, count = hash_line.split(':')
                if hash_suffix == suffix:
                    return True, int(count)
            return False, 0
        else:
            # API error, assume not breached but log it
            return False, -1
    except Exception as e:
        # Network error or timeout, assume not breached
        print(f"Breach check error: {e}")
        return False, -1


def get_password_age_days(created_at):
    """Calculate password age in days"""
    from django.utils import timezone
    return (timezone.now() - created_at).days

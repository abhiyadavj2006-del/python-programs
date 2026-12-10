# 05_password_strength.py
# Topic: Regex - checking password strength
# This program scores a password with regex checks: length of 8
# or more, an uppercase letter, a lowercase letter, a digit, and
# a special character. 0-2 is Weak, 3-4 is Medium, 5 is Strong.

import re


def password_score(password):
    """Return a score from 0 to 5 for the password."""
    score = 0
    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    return score


def strength(password):
    score = password_score(password)
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"


for password in ("Pass123!", "abc", "password123"):  # change these values to try your own input
    print(f"{password!r}: score {password_score(password)}/5 -> {strength(password)}")

# Sample run:
#   $ python3 05_password_strength.py
#   Output:
#   'Pass123!': score 5/5 -> Strong
#   'abc': score 1/5 -> Weak
#   'password123': score 3/5 -> Medium

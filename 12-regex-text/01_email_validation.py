# 01_email_validation.py
# Topic: Regex - validating an email address
# This program checks email addresses against a regex pattern:
# some text, then @, then a domain, then a dot and a suffix.

import re

pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"


def is_valid_email(email):
    """Return True if email matches the pattern, else False."""
    return re.match(pattern, email) is not None


emails = [  # change these values to try your own input
    "abhi@example.com",
    "abhi.example.com",
    "abhi@.com",
    "abhi.yadav+test@mail.co.in",
]

for email in emails:
    print(f"{email:28} -> {'valid' if is_valid_email(email) else 'invalid'}")

# Sample run:
#   $ python3 01_email_validation.py
#   Output:
#   abhi@example.com             -> valid
#   abhi.example.com             -> invalid
#   abhi@.com                    -> invalid
#   abhi.yadav+test@mail.co.in   -> valid

# 04_extract_urls.py
# Topic: Regex - finding URLs in text
# This program extracts every http/https URL from a block of
# text with a regex, and also counts them.

import re

text = (  # change this value to try your own input
    "Visit https://www.python.org for docs and "
    "https://github.com/abhiyadavj2006-del for my projects."
)

urls = re.findall(r"https?://[^\s]+", text)
print("Text:", text)
print("URLs found:", urls)
print("Count:", len(urls))

# Sample run:
#   $ python3 04_extract_urls.py
#   Output:
#   Text: Visit https://www.python.org for docs and https://github.com/abhiyadavj2006-del for my projects.
#   URLs found: ['https://www.python.org', 'https://github.com/abhiyadavj2006-del']
#   Count: 2

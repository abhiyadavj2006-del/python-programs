# Toggle Case — Strings
# Changes every uppercase letter to lowercase and vice versa.

# change this value to try your own input
text = "Hello PyThon 123!"

toggled = ""
for ch in text:
    if ch.isupper():
        toggled += ch.lower()
    elif ch.islower():
        toggled += ch.upper()
    else:
        toggled += ch  # digits, spaces and symbols stay the same

print("Original :", text)
print("Toggled  :", toggled)

# Sample run:
# $ python3 07_case_toggle.py
# Original : Hello PyThon 123!
# Toggled  : hELLO pYtHON 123!

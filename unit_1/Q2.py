

import re
import string

text = input("Enter paragraph: ")
password = input("Enter password: ")

words = re.findall(r"\b\w+\b", text)
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]

print("\nTEXT FORENSICS REPORT")

print("Word Count:", len(words))
print("Sentence Count:", len(sentences))

print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special Symbols:",
      sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", sum(c.isspace() for c in text))

palindrome_words = [
    w for w in words
    if len(w) > 1 and w.lower() == w.lower()[::-1]
]

print("Palindrome Words:", palindrome_words)
print("Reversed Words:", [w[::-1] for w in words])

masked = re.sub(
    r"([A-Za-z0-9])[A-Za-z0-9._%+-]*(@[\w.-]+)",
    r"\1***\2", text
)

print("Masked Preview:", masked[:250])

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and
    any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    not any(c.isspace() for c in password)
]

print("\nPASSWORD SECURITY REPORT")

for i, result in enumerate(rules, 1):
    print(f"Rule {i}: {'PASS' if result else 'FAIL'}")

score = sum(rules)
print("Password Strength:", score, "/5")
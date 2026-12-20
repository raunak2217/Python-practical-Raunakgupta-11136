
import string
def mask_token(tok):
    """Mask emails and long phone numbers using slicing."""
    if "@" in tok:
        local, domain = tok.split("@", 1)
        return local[0] + "*" * (len(local) - 1) + "@" + domain
    digits = tok.strip(string.punctuation)
    if digits.isdigit() and len(digits) >= 10:
        return "*" * (len(digits) - 4) + digits[-4:]
    return tok
def text_report(text):
    words = [w.strip(string.punctuation) for w in text.split()]
    words = [w for w in words if w]
    sentences = sum(text.count(c) for c in ".!?")
    print("\n----- TEXT REPORT -----")
    print("Word count     :", len(words))
    print("Sentence count :", sentences)
    print("Uppercase      :", sum(c.isupper() for c in text))
    print("Lowercase      :", sum(c.islower() for c in text))
    print("Digits         :", sum(c.isdigit() for c in text))
    print("Spaces         :", text.count(" "))
    print("Special symbols:", sum(c in string.punctuation for c in text))
    pal = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    print("Palindrome words:", pal if pal else "None")
    print("Reversed words  :", " ".join(w[::-1] for w in words))
    print("Masked preview  :", " ".join(mask_token(t) for t in text.split()))
def password_audit(pwd):
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Mixed case": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "Contains digit": any(c.isdigit() for c in pwd),
        "Contains symbol": any(c in string.punctuation for c in pwd),
        "No spaces": " " not in pwd,
    }
    score = sum(rules.values())
    print("\n----- PASSWORD AUDIT -----")
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
    label = ["Very Weak", "Very Weak", "Weak", "Moderate", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")
if __name__ == "__main__":
    para = input("Enter a paragraph: ")
    pwd = input("Enter candidate password: ")
    text_report(para)
    password_audit(pwd)

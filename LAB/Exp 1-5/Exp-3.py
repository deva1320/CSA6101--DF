
# Phishing Email Detection

sender = input("Enter sender email: ")
subject = input("Enter email subject: ")
body = input("Enter email body: ")

suspicious_words = [
    "urgent", "verify", "password",
    "click here", "account blocked",
    "bank details", "free prize"
]

score = 0

# Check sender
if "@" not in sender or sender.endswith("@gmail.com"):
    score += 1
    print("Suspicious sender detected!")

# Check subject
for word in suspicious_words:
    if word in subject.lower():
        score += 1

# Check email body
for word in suspicious_words:
    if word in body.lower():
        score += 1

print("\nPHISHING EMAIL ANALYSIS")
print("----------------------------")

if score >= 2:
    print("Result: Phishing Email Detected")
else:
    print("Result: Email Appears Safe")

print("Suspicious Score:", score)

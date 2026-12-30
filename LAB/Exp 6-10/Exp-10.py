
from email import message_from_string

# Sample raw email
raw_email = """From: bank@gmail.com
To: user@example.com
Reply-To: attacker@fake.com
Subject: Verify Your Bank Account
Received: from unknown-server.com

This is a sample email message.
"""

# Parse email headers
email_data = message_from_string(raw_email)

sender = email_data.get("From")
reply_to = email_data.get("Reply-To")
subject = email_data.get("Subject")

print("EMAIL HEADER ANALYSIS")
print("--------------------------------")

print("Sender:", sender)
print("Reply-To:", reply_to)
print("Subject:", subject)

# Check for spoofing indicator
if reply_to and reply_to.lower() != sender.lower():
    print("Warning: Possible Email Spoofing Detected")
else:
    print("Email Status: No Spoofing Indicator Found")

print("--------------------------------")

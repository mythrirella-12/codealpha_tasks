
import re

print("===== EMAIL EXTRACTOR =====")

text = input("Enter text: ")

emails = re.findall(
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    text
)

if emails:
    emails = list(set(emails))

    print("\nEmail addresses found:")

    for email in emails:
        print(email)

    with open("extracted_emails.txt", "w") as file:
        for email in emails:
            file.write(email + "\n")

    print("\nEmails saved to extracted_emails.txt")

else:
    print("No email addresses found.")

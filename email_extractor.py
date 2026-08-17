import re


def extract_emails():
    # Read the input file
    with open("contacts.txt", "r") as file:
        text = file.read()

    # Find email addresses
    email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    emails = re.findall(email_pattern, text)

    # Remove duplicate emails
    emails = list(dict.fromkeys(emails))

    # Display extracted emails
    print("\n===== EMAIL EXTRACTOR =====")

    if emails:
        print("\nEmail addresses found:")

        for email in emails:
            print(email)

        # Save emails to output file
        with open("extracted_emails.txt", "w") as file:
            for email in emails:
                file.write(email + "\n")

        print("\nTotal emails found:", len(emails))
        print("Saved to: extracted_emails.txt")

    else:
        print("\nNo email addresses found.")


# Start the program
extract_emails()
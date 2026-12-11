import csv

suspicious_words = [
    "urgent",
    "immediately",
    "blocked",
    "verify",
    "suspended"
]

sensitive_words = [
    "password",
    "bank details",
    "credit card",
    "otp",
    "pin"
]


def analyze_email(email):
    email = str(email).lower()
    score = 0
    reasons = []

    for word in suspicious_words:
        if word in email:
            score += 2
            reasons.append(
                f"Urgent or suspicious word: {word}"
            )

    for word in sensitive_words:
        if word in email:
            score += 3
            reasons.append(
                f"Sensitive information request: {word}"
            )

    if score >= 4:
        risk_level = "HIGH"
    elif score >= 2:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return score, risk_level, reasons


def main():
    results = []

    with open("sample_emails.csv", "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            email_id = row["Email_ID"]
            email = row["Email_Text"]

            score, risk_level, reasons = analyze_email(email)

            print(f"\nEmail {email_id}")
            print(f"Risk Score: {score}")
            print(f"Risk Level: {risk_level}")
            print("Reasons:")

            if reasons:
                for reason in reasons:
                    print("-", reason)
            else:
                print("No warning signs detected.")

            results.append({
                "Email_ID": email_id,
                "Risk_Score": score,
                "Risk_Level": risk_level,
                "Reasons": "; ".join(reasons)
            })

    with open("results.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "Email_ID",
            "Risk_Score",
            "Risk_Level",
            "Reasons"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print("\nResults saved successfully!")


if __name__ == "__main__":
    main()

# Email Risk Analyzer

## Project Description
Email Risk Analyzer is a Python-based project that detects suspicious emails and identifies possible phishing warning signs.

## Technologies Used
- Python
- Regular Expressions
- CSV

## Features
- Detects suspicious words.
- Identifies requests for passwords and OTPs.
- Extracts links from emails.
- Detects links containing raw IP addresses.
- Calculates email risk scores.
- Classifies emails as LOW, MEDIUM, or HIGH risk.

## Risk Scoring Rules
- Suspicious words: 2 points each.
- Sensitive information requests: 3 points each.
- Raw IP address links: 3 points.
- LOW: 0–2 points.
- MEDIUM: 3–5 points.
- HIGH: 6 or more points.

## Sample Emails
10 fictional emails are used for testing:
5 Safe and 5 Suspicious.

## Limitations
This is a rule-based educational project.
It may produce false alarms or miss sophisticated phishing emails.
A LOW risk result does not guarantee that an email is safe.

## How to Run
1. Install Python.
2. Open the project folder.
3. Run:

   py email_analyzer.py

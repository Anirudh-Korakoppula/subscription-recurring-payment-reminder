# Subscription and Recurring Payment Reminder System

**Project type:** Individual Python console application  
**Difficulty:** Medium  
**Currency:** Indian Rupees (₹)  
**Storage:** JSON files  
**Python requirement:** Python 3.9 or later recommended  
**External packages:** None (Python standard library only)

## 1. Problem Statement

People use multiple recurring services such as streaming platforms, software tools and learning platforms. Remembering each renewal date and tracking recurring expenses can be difficult. This application stores subscription details, displays upcoming and overdue renewals, records payments and summarizes expenses.

## 2. Objectives

- Maintain subscription details and unique IDs.
- Support Monthly, Quarterly and Yearly billing.
- Calculate renewal dates after a payment is recorded.
- Display upcoming payments within the next 30 days.
- Identify overdue active subscriptions.
- Prevent duplicate payment records for a renewal period.
- Maintain payment history.
- Display a monthly-equivalent expense estimate and payments recorded in the current month.

## 3. Features

1. Add a subscription.
2. View all subscriptions.
3. Update an active subscription.
4. Cancel a subscription.
5. Search by service name or subscription ID.
6. View upcoming payments (next 30 days, including today).
7. View overdue payments.
8. Record a payment when its renewal date is due or overdue.
9. View payment history.
10. View monthly expense summary.
11. View active subscriptions.
12. View cancelled subscriptions.

## 4. Technologies and Python Concepts

- Python 3
- Classes and objects (OOP)
- Functions and modules
- Lists and dictionaries
- Conditional statements and loops
- Exception handling
- JSON file handling
- `datetime` and `calendar`
- Basic regular expressions

## 5. Project Structure

```text
Subscription-Reminder-System/
├── main.py
├── models/
│   ├── subscription.py
│   └── payment.py
├── services/
│   ├── subscription_service.py
│   ├── payment_service.py
│   └── reminder_service.py
├── utils/
│   ├── date_utils.py
│   ├── validators.py
│   └── storage.py
├── reports/
│   └── expense_report.py
├── data/
│   ├── subscriptions.json
│   └── payments.json
├── tests/
│   └── test_project.py
├── docs/
│   ├── PROJECT_DESIGN.md
│   ├── TEST_CASES.md
│   ├── PRESENTATION_OUTLINE.md
│   ├── VIDEO_SCRIPT.md
│   └── VIVA_QUESTIONS.md
├── screenshots/
├── README.md
└── requirements.txt
```

## 6. Installation and Execution

1. Install Python 3.9 or later.
2. Open this folder in Visual Studio Code.
3. Open the integrated terminal.
4. Run:

```bash
python --version
python main.py
```

On Windows, if `python` is not recognized, try:

```bash
py main.py
```

The application creates `data/subscriptions.json` and `data/payments.json` automatically the first time it runs. No `pip install` command is required.

## 7. How to Use

- Select a menu number.
- Enter subscription details when requested.
- Save the generated subscription ID; use it for updates, cancellation and payments.
- Upcoming payments are active subscriptions due today or within 30 days.
- Overdue payments are active subscriptions with a renewal date before today.
- Record Payment is available only on or after the renewal date.
- After a payment, the next renewal date advances by the subscription frequency.

## 8. Business Rules

- Subscription IDs are generated uniquely (for example, `SUB0001`).
- Amount must be greater than zero.
- Frequency must be Monthly, Quarterly or Yearly.
- Renewal date cannot be before start date.
- Cancelled subscriptions do not appear in reminder lists and cannot be paid.
- A payment is associated with a subscription ID and renewal date.
- A payment cannot be recorded before its renewal date.
- The next renewal date advances after a successful payment.
- Payment history is retained after a subscription is cancelled.

## 9. Expense Summary Definition

The active subscription total is a **monthly-equivalent estimate**:
- Monthly amount is counted as-is.
- Quarterly amount is divided by 3.
- Yearly amount is divided by 12.

“Payments recorded this month” is the sum of payment records whose payment date falls in the current calendar month. These are two different measures and should not be confused.

## 10. Data Storage

- `subscriptions.json`: subscription ID, service name, amount, frequency, start date, next renewal date and status.
- `payments.json`: payment ID, subscription ID, service name, amount, renewal date and payment date.

The JSON files are created automatically. Back up the `data` folder to preserve records.

## 11. Testing

Run the automated tests from the project root:

```bash
python -m unittest discover -s tests -v
```

Manual test scenarios are listed in `docs/TEST_CASES.md`.

## 12. Scope and Limitations

This is a local console application. It does not process real payments or connect to banks. It does not send SMS, email or push notifications. Reminders are displayed only when the user selects the relevant menu option. Data is stored locally in JSON files and is not shared between devices.

## 13. Individual Contribution

**Developer:** Anirudh Korakoppula  
**Contribution:** Individual project design, Python implementation, subscription and payment logic, validation, file persistence, testing and documentation.

Update the developer name if your institute requires a different name format.

## 14. Future Enhancements

- Desktop or web user interface.
- Export reports to CSV or PDF.
- Configurable reminder window.
- Multiple user profiles.
- Optional email notifications (outside current project scope).

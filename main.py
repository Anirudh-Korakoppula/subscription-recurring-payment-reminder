from services.subscription_service import SubscriptionService
from services.payment_service import PaymentService
from services.reminder_service import ReminderService
from reports.expense_report import ExpenseReport
from utils.validators import read_non_empty, read_amount, read_date, read_choice
from utils.date_utils import format_date


def print_header():
    print("\n" + "=" * 65)
    print("       SUBSCRIPTION AND RECURRING PAYMENT REMINDER SYSTEM")
    print("=" * 65)


def print_menu():
    print("""
1.  Add New Subscription
2.  View All Subscriptions
3.  Update Subscription
4.  Cancel Subscription
5.  Search Subscription
6.  View Upcoming Payments
7.  View Overdue Payments
8.  Record Payment
9.  View Payment History
10. View Monthly Expense Summary
11. View Active Subscriptions
12. View Cancelled Subscriptions
0.  Exit
""")


def show_subscriptions(subscriptions):
    if not subscriptions:
        print("No subscriptions found.")
        return
    print("-" * 95)
    print(f"{'ID':<8}{'SERVICE':<22}{'AMOUNT':>12}{'FREQUENCY':>14}{'NEXT RENEWAL':>18}{'STATUS':>12}")
    print("-" * 95)
    for item in subscriptions:
        print(
            f"{item['id']:<8}{item['service_name'][:20]:<22}"
            f"{item['amount']:>12.2f}{item['frequency']:>14}"
            f"{format_date(item['next_renewal_date']):>18}{item['status']:>12}"
        )
    print("-" * 95)


def add_subscription(service):
    print("\n--- Add New Subscription ---")
    name = read_non_empty("Service name: ")
    amount = read_amount("Amount (₹): ")
    frequency = read_choice("Frequency (Monthly/Quarterly/Yearly): ",
                            ["monthly", "quarterly", "yearly"]).title()
    start_date = read_date("Start date (DD-MM-YYYY): ")
    next_date = read_date("Next renewal date (DD-MM-YYYY): ")
    try:
        item = service.add_subscription(name, amount, frequency, start_date, next_date)
        print(f"Subscription added successfully. Your subscription ID is {item['id']}.")
    except ValueError as exc:
        print(f"Unable to add subscription: {exc}")


def update_subscription(service):
    print("\n--- Update Subscription ---")
    sub_id = read_non_empty("Subscription ID: ").upper()
    current = service.get_subscription(sub_id)
    if not current:
        print("Subscription not found.")
        return
    print("Leave a field blank to keep its current value.")
    name = input(f"Service name [{current['service_name']}]: ").strip()
    amount_text = input(f"Amount [{current['amount']}]: ").strip()
    frequency = input(f"Frequency [{current['frequency']}]: ").strip()
    next_date_text = input(
        f"Next renewal date [{format_date(current['next_renewal_date'])}] (DD-MM-YYYY): "
    ).strip()
    changes = {}
    if name:
        changes["service_name"] = name
    if amount_text:
        try:
            changes["amount"] = float(amount_text)
            if changes["amount"] <= 0:
                raise ValueError
        except ValueError:
            print("Amount must be a number greater than zero.")
            return
    if frequency:
        if frequency.lower() not in ("monthly", "quarterly", "yearly"):
            print("Invalid frequency.")
            return
        changes["frequency"] = frequency.title()
    if next_date_text:
        try:
            from utils.date_utils import parse_date
            changes["next_renewal_date"] = parse_date(next_date_text).isoformat()
        except ValueError as exc:
            print(exc)
            return
    try:
        service.update_subscription(sub_id, changes)
        print("Subscription updated successfully.")
    except ValueError as exc:
        print(exc)


def cancel_subscription(service):
    sub_id = read_non_empty("Subscription ID to cancel: ").upper()
    try:
        service.cancel_subscription(sub_id)
        print("Subscription cancelled. It will no longer generate reminders.")
    except ValueError as exc:
        print(exc)


def search_subscription(service):
    term = read_non_empty("Enter service name or subscription ID: ")
    results = service.search_subscriptions(term)
    show_subscriptions(results)


def show_payments(items, heading):
    print(f"\n--- {heading} ---")
    if not items:
        print("No matching payments.")
        return
    for item in items:
        print(
            f"{item['service_name']} ({item['id']}) | ₹{item['amount']:.2f} | "
            f"Renewal: {format_date(item['next_renewal_date'])} | {item['status']}"
        )


def record_payment(subscription_service, payment_service):
    print("\n--- Record Payment ---")
    sub_id = read_non_empty("Subscription ID: ").upper()
    try:
        payment = payment_service.record_payment(sub_id)
        print(
            f"Payment recorded successfully for {payment['service_name']} "
            f"(₹{payment['amount']:.2f}) on {format_date(payment['payment_date'])}."
        )
        updated = subscription_service.get_subscription(sub_id)
        print(f"Next renewal date: {format_date(updated['next_renewal_date'])}")
    except ValueError as exc:
        print(f"Payment not recorded: {exc}")


def show_payment_history(payment_service):
    history = payment_service.get_payment_history()
    print("\n--- Payment History ---")
    if not history:
        print("No payment records found.")
        return
    for payment in sorted(history, key=lambda x: (x["payment_date"], x["id"]), reverse=True):
        print(
            f"{payment['payment_id']} | {payment['service_name']} | "
            f"₹{payment['amount']:.2f} | Renewal period: "
            f"{format_date(payment['renewal_date'])} | Paid: "
            f"{format_date(payment['payment_date'])}"
        )


def main():
    subscription_service = SubscriptionService()
    payment_service = PaymentService(subscription_service)
    reminder_service = ReminderService(subscription_service)
    expense_report = ExpenseReport(subscription_service, payment_service)

    while True:
        print_header()
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_subscription(subscription_service)
        elif choice == "2":
            show_subscriptions(subscription_service.get_all_subscriptions())
        elif choice == "3":
            update_subscription(subscription_service)
        elif choice == "4":
            cancel_subscription(subscription_service)
        elif choice == "5":
            search_subscription(subscription_service)
        elif choice == "6":
            show_payments(reminder_service.get_upcoming_payments(), "Upcoming Payments")
        elif choice == "7":
            show_payments(reminder_service.get_overdue_payments(), "Overdue Payments")
        elif choice == "8":
            record_payment(subscription_service, payment_service)
        elif choice == "9":
            show_payment_history(payment_service)
        elif choice == "10":
            summary = expense_report.get_monthly_summary()
            print("\n--- Monthly Expense Summary ---")
            print(f"Month: {summary['month']}")
            print(f"Active monthly-equivalent expense: ₹{summary['estimated_monthly_total']:.2f}")
            print(f"Payments recorded this month: ₹{summary['paid_this_month']:.2f}")
        elif choice == "11":
            show_subscriptions(subscription_service.get_active_subscriptions())
        elif choice == "12":
            show_subscriptions(subscription_service.get_cancelled_subscriptions())
        elif choice == "0":
            print("Thank you for using Subscription Reminder System. Goodbye!")
            break
        else:
            print("Invalid menu option. Please choose a valid option.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()

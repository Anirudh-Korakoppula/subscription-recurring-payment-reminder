from datetime import date
from models.subscription import Subscription
from utils.date_utils import parse_date
from utils.storage import load_json, save_json


class SubscriptionService:
    def __init__(self, file_path="data/subscriptions.json"):
        self.file_path = file_path
        self.subscriptions = load_json(file_path, [])

    def _save(self):
        save_json(self.file_path, self.subscriptions)

    def _next_id(self):
        numbers = []
        for item in self.subscriptions:
            try:
                numbers.append(int(item["id"].replace("SUB", "")))
            except (ValueError, KeyError):
                continue
        return f"SUB{max(numbers, default=0) + 1:04d}"

    def add_subscription(self, service_name, amount, frequency, start_date, next_date):
        if float(amount) <= 0:
            raise ValueError("Amount must be greater than zero.")
        if frequency.title() not in Subscription.VALID_FREQUENCIES:
            raise ValueError("Frequency must be Monthly, Quarterly, or Yearly.")
        start = date.fromisoformat(start_date)
        renewal = date.fromisoformat(next_date)
        if renewal < start:
            raise ValueError("Next renewal date cannot be before the start date.")
        item = Subscription(
            self._next_id(), service_name, amount, frequency,
            start.isoformat(), renewal.isoformat()
        ).to_dict()
        self.subscriptions.append(item)
        self._save()
        return item

    def get_all_subscriptions(self):
        return list(self.subscriptions)

    def get_subscription(self, subscription_id):
        return next((s for s in self.subscriptions if s["id"] == subscription_id), None)

    def update_subscription(self, subscription_id, changes):
        item = self.get_subscription(subscription_id)
        if not item:
            raise ValueError("Subscription not found.")
        if item["status"] == "Cancelled":
            raise ValueError("Cancelled subscriptions cannot be updated.")
        if "amount" in changes and float(changes["amount"]) <= 0:
            raise ValueError("Amount must be greater than zero.")
        if "frequency" in changes and changes["frequency"].title() not in Subscription.VALID_FREQUENCIES:
            raise ValueError("Invalid frequency.")
        if "next_renewal_date" in changes:
            date.fromisoformat(changes["next_renewal_date"])
        for key, value in changes.items():
            if key in ("service_name", "amount", "frequency", "next_renewal_date"):
                item[key] = value.title() if key == "frequency" else value
        self._save()
        return item

    def cancel_subscription(self, subscription_id):
        item = self.get_subscription(subscription_id)
        if not item:
            raise ValueError("Subscription not found.")
        item["status"] = "Cancelled"
        self._save()

    def search_subscriptions(self, term):
        term = term.lower()
        return [
            item for item in self.subscriptions
            if term in item["service_name"].lower() or term in item["id"].lower()
        ]

    def get_active_subscriptions(self):
        return [s for s in self.subscriptions if s["status"] == "Active"]

    def get_cancelled_subscriptions(self):
        return [s for s in self.subscriptions if s["status"] == "Cancelled"]

    def advance_after_payment(self, subscription_id, paid_renewal_date, new_renewal_date):
        item = self.get_subscription(subscription_id)
        if not item:
            raise ValueError("Subscription not found.")
        if item["status"] != "Active":
            raise ValueError("Only active subscriptions can be paid.")
        if item["next_renewal_date"] != paid_renewal_date:
            raise ValueError("The renewal date has changed. Refresh and try again.")
        item["next_renewal_date"] = new_renewal_date
        self._save()

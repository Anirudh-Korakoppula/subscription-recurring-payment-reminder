from datetime import date
from models.payment import Payment
from utils.date_utils import next_renewal_date
from utils.storage import load_json, save_json


class PaymentService:
    def __init__(self, subscription_service, file_path="data/payments.json"):
        self.subscription_service = subscription_service
        self.file_path = file_path
        self.payments = load_json(file_path, [])

    def _save(self):
        save_json(self.file_path, self.payments)

    def _next_payment_id(self):
        numbers = []
        for payment in self.payments:
            try:
                numbers.append(int(payment["payment_id"].replace("PAY", "")))
            except (ValueError, KeyError):
                continue
        return f"PAY{max(numbers, default=0) + 1:04d}"

    def record_payment(self, subscription_id):
        subscription = self.subscription_service.get_subscription(subscription_id)
        if not subscription:
            raise ValueError("Subscription not found.")
        if subscription["status"] != "Active":
            raise ValueError("Cancelled subscriptions cannot receive payments.")

        renewal_date = subscription["next_renewal_date"]
        duplicate = any(
            p["subscription_id"] == subscription_id and p["renewal_date"] == renewal_date
            for p in self.payments
        )
        if duplicate:
            raise ValueError("Payment already exists for this renewal period.")

        payment_date = date.today()
        renewal = date.fromisoformat(renewal_date)
        # A payment is allowed on or after its renewal date to avoid recording
        # a future payment as already completed.
        if payment_date < renewal:
            raise ValueError("This renewal is not due yet. You cannot record it as paid.")

        new_renewal = next_renewal_date(renewal, subscription["frequency"])
        payment = Payment(
            self._next_payment_id(), subscription_id, subscription["service_name"],
            subscription["amount"], renewal_date, payment_date.isoformat()
        ).to_dict()

        self.payments.append(payment)
        self._save()
        try:
            self.subscription_service.advance_after_payment(
                subscription_id, renewal_date, new_renewal
            )
        except Exception:
            # Roll back the payment list if subscription update fails.
            self.payments.pop()
            self._save()
            raise
        return payment

    def get_payment_history(self, subscription_id=None):
        if subscription_id:
            return [p for p in self.payments if p["subscription_id"] == subscription_id]
        return list(self.payments)

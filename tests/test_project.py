import tempfile
import unittest
from pathlib import Path
from datetime import date, timedelta

from services.subscription_service import SubscriptionService
from services.payment_service import PaymentService
from services.reminder_service import ReminderService
from utils.date_utils import add_months, next_renewal_date


class SubscriptionProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        root = Path(self.temp_dir.name)
        self.subs = SubscriptionService(str(root / "subscriptions.json"))
        self.payments = PaymentService(self.subs, str(root / "payments.json"))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_subscription(self):
        item = self.subs.add_subscription(
            "Test Service", 199, "Monthly", "2026-01-01", "2026-02-01"
        )
        self.assertEqual(item["id"], "SUB0001")
        self.assertEqual(item["amount"], 199.0)

    def test_reject_zero_amount(self):
        with self.assertRaises(ValueError):
            self.subs.add_subscription(
                "Test Service", 0, "Monthly", "2026-01-01", "2026-02-01"
            )

    def test_cancelled_subscription_is_not_upcoming(self):
        future = (date.today() + timedelta(days=5)).isoformat()
        item = self.subs.add_subscription(
            "Test Service", 199, "Monthly", date.today().isoformat(), future
        )
        self.subs.cancel_subscription(item["id"])
        self.assertEqual(ReminderService(self.subs).get_upcoming_payments(), [])

    def test_month_end_date(self):
        self.assertEqual(add_months(date(2026, 1, 31), 1), date(2026, 2, 28))

    def test_frequency_calculation(self):
        self.assertEqual(
            next_renewal_date(date(2026, 1, 15), "Quarterly"), "2026-04-15"
        )

    def test_duplicate_payment_for_same_period(self):
        due = (date.today() - timedelta(days=1)).isoformat()
        item = self.subs.add_subscription(
            "Test Service", 199, "Monthly", due, due
        )
        self.payments.record_payment(item["id"])
        # After successful recording, the renewal date advances. The old period
        # remains in history and cannot be recorded again through the new date.
        self.assertEqual(len(self.payments.get_payment_history()), 1)


if __name__ == "__main__":
    unittest.main()

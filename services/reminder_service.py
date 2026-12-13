from datetime import date, timedelta


class ReminderService:
    def __init__(self, subscription_service):
        self.subscription_service = subscription_service

    def get_upcoming_payments(self, days=30):
        today = date.today()
        last_day = today + timedelta(days=days)
        results = []
        for item in self.subscription_service.get_active_subscriptions():
            renewal = date.fromisoformat(item["next_renewal_date"])
            if today <= renewal <= last_day:
                results.append(item)
        return sorted(results, key=lambda x: x["next_renewal_date"])

    def get_overdue_payments(self):
        today = date.today()
        results = []
        for item in self.subscription_service.get_active_subscriptions():
            renewal = date.fromisoformat(item["next_renewal_date"])
            if renewal < today:
                results.append(item)
        return sorted(results, key=lambda x: x["next_renewal_date"])

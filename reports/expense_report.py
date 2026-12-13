from datetime import date


class ExpenseReport:
    def __init__(self, subscription_service, payment_service):
        self.subscription_service = subscription_service
        self.payment_service = payment_service

    def get_monthly_summary(self, year=None, month=None):
        today = date.today()
        year = year or today.year
        month = month or today.month

        # Normalize recurring subscription prices to a monthly estimate.
        monthly_total = 0.0
        for item in self.subscription_service.get_active_subscriptions():
            amount = float(item["amount"])
            if item["frequency"] == "Monthly":
                monthly_total += amount
            elif item["frequency"] == "Quarterly":
                monthly_total += amount / 3
            elif item["frequency"] == "Yearly":
                monthly_total += amount / 12

        paid_total = sum(
            float(p["amount"]) for p in self.payment_service.get_payment_history()
            if date.fromisoformat(p["payment_date"]).year == year
            and date.fromisoformat(p["payment_date"]).month == month
        )
        return {
            "month": f"{year}-{month:02d}",
            "estimated_monthly_total": round(monthly_total, 2),
            "paid_this_month": round(paid_total, 2),
        }

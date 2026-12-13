class Payment:
    """Represents a recorded payment for one renewal period."""

    def __init__(self, payment_id, subscription_id, service_name, amount,
                 renewal_date, payment_date):
        self.payment_id = payment_id
        self.subscription_id = subscription_id
        self.service_name = service_name
        self.amount = round(float(amount), 2)
        self.renewal_date = renewal_date
        self.payment_date = payment_date

    def to_dict(self):
        return {
            "payment_id": self.payment_id,
            "subscription_id": self.subscription_id,
            "service_name": self.service_name,
            "amount": self.amount,
            "renewal_date": self.renewal_date,
            "payment_date": self.payment_date,
        }

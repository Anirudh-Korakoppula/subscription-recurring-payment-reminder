class Subscription:
    """Represents one recurring service subscription."""

    VALID_FREQUENCIES = ("Monthly", "Quarterly", "Yearly")
    VALID_STATUSES = ("Active", "Cancelled")

    def __init__(self, subscription_id, service_name, amount, frequency,
                 start_date, next_renewal_date, status="Active"):
        if not service_name or not service_name.strip():
            raise ValueError("Service name cannot be empty.")
        if float(amount) <= 0:
            raise ValueError("Amount must be greater than zero.")
        if frequency.title() not in self.VALID_FREQUENCIES:
            raise ValueError("Frequency must be Monthly, Quarterly, or Yearly.")

        self.id = subscription_id
        self.service_name = service_name.strip()
        self.amount = round(float(amount), 2)
        self.frequency = frequency.title()
        self.start_date = start_date
        self.next_renewal_date = next_renewal_date
        self.status = status.title()

    def to_dict(self):
        return {
            "id": self.id,
            "service_name": self.service_name,
            "amount": self.amount,
            "frequency": self.frequency,
            "start_date": self.start_date,
            "next_renewal_date": self.next_renewal_date,
            "status": self.status,
        }

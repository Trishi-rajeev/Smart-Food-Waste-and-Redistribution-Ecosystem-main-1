from agents.delivery import Delivery
from datetime import datetime

class Transporter:
    def __init__(self, transporter_id, name, phone, email):
        self.transporter_id = transporter_id
        self.name = name
        self.phone = phone
        self.email = email
        self.deliveries = []

    def view_deliveries(self):
        return self.deliveries

    def deliver(self, donation, beneficiary):
        delivery = Delivery(
            delivery_id=len(self.deliveries) + 1,
            delivery_date=datetime.now(),
            status="livré",
            transporter_id=self.transporter_id,
            donation_id=donation.donation_id,
            beneficiary_id=beneficiary.id_beneficiary
        )
        self.deliveries.append(delivery)
        donation.update_status("livré")
        beneficiary.deliveries.append(delivery)
        print(f"🚚 Livraison {delivery.delivery_id} effectuée par {self.name}.")
        return delivery
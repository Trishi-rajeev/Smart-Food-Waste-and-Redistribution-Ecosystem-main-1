class Delivery:
    def __init__(self, delivery_id, delivery_date, status, transporter_id, donation_id, beneficiary_id):
        self.delivery_id = delivery_id
        self.delivery_date = delivery_date
        self.status = status
        self.transporter_id = transporter_id
        self.donation_id = donation_id
        self.beneficiary_id = beneficiary_id

    def update_status(self, new_status):
        self.status = new_status
class Donation:
    def __init__(self, donation_id, date, type_food, description, quantity, id_donor, id_beneficiary=None):
        self.donation_id = donation_id
        self.date = date
        self.type = type_food
        self.description = description
        self.quantity = quantity
        self.status = "en attente"
        self.id_donor = id_donor
        self.id_beneficiary = id_beneficiary

    def update_status(self, new_status):
        self.status = new_status
        print(f"🔄 Don {self.donation_id} statut mis à jour : {new_status}")
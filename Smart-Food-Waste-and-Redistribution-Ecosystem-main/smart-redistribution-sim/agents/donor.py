class Donor:
    def __init__(self, id_donor, name, email, password, address, phone):
        self.id_donor = id_donor
        self.name = name
        self.email = email
        self.password = password
        self.address = address
        self.phone = phone
        self.donations = []

    def make_donation(self, donation):
        self.donations.append(donation)
        print(f"✅ Don {donation.donation_id} créé par {self.name}.")

    def track_donation_status(self, donation_id):
        for donation in self.donations:
            if donation.donation_id == donation_id:
                print(f"🔎 Status du don {donation_id} : {donation.status}")
                return donation.status
        print(f"⚠️ Don {donation_id} introuvable.")
        return None
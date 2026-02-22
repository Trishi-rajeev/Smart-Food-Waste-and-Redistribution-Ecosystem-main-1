class Beneficiary:
    def __init__(self, id_beneficiary, name, address, priority_need, phone):
        self.id_beneficiary = id_beneficiary
        self.name = name
        self.address = address
        self.priority_need = priority_need
        self.phone = phone
        self.deliveries = []

    def declare_need(self, need):
        print(f"📣 {self.name} a exprimé le besoin : {need}")
    
    def track_deliveries(self):
        liste_statuts = []
        for delivery in self.deliveries:
            liste_statuts.append((delivery.delivery_id, delivery.status))
        return liste_statuts
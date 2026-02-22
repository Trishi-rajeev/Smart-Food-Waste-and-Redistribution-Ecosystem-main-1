from datetime import datetime
class AI_System:
    def __init__(self, system_id, version="1.0"):
        self.system_id = system_id
        self.version = version
        self.last_update = datetime.now()
        self.status = "actif"
    
    def match_donations_by_need_and_priority(self, donations, beneficiaries):
        matched = {}
        used_beneficiaries = set()

        for donation in donations:
            # Essayer de matcher avec un bénéficiaire "priorité haute" en premier
            for beneficiary in beneficiaries:
                if beneficiary.id_beneficiary not in used_beneficiaries and beneficiary.priority_need.lower() == "haute":
                    matched[donation] = beneficiary
                    used_beneficiaries.add(beneficiary.id_beneficiary)
                    break
            else:
                # Sinon matcher avec n'importe quel autre bénéficiaire
                for beneficiary in beneficiaries:
                    if beneficiary.id_beneficiary not in used_beneficiaries:
                        matched[donation] = beneficiary
                        used_beneficiaries.add(beneficiary.id_beneficiary)
                        break
        return matched
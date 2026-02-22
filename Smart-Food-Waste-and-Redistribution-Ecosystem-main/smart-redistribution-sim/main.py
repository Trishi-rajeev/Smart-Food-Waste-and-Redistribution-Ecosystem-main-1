import pandas as pd
import random
from datetime import datetime
from agents.donor import Donor
from agents.beneficiary import Beneficiary
from agents.donation import Donation
from agents.transporter import Transporter
from optimizer.ai_system import AI_System

try:
    df_donors = pd.read_csv("data/sample_donors-1.csv")
    df_beneficiaries = pd.read_csv("data/sample_beneficiaries_realistic.csv")
    df_food_items = pd.read_csv("data/sample_food_items_50_solid_corrected.csv")
    df_transporters = pd.read_csv("data/sample_transporters.csv")
except FileNotFoundError as e:
    print(f"Fichier manquant : {e}")
    exit()

donors = []
for _, row in df_donors.iterrows():
    donor = Donor(
        id_donor=row["id_donor"],
        name=row["name"],
        email=row["email"],
        password=row["password"],
        address=row["address"],
        phone=row["phone"]
    )
    donors.append(donor)

beneficiaries = []
for _, row in df_beneficiaries.iterrows():
    beneficiary = Beneficiary(
        id_beneficiary=row["id_beneficiary"],
        name=row["name"],
        address=row["address"],
        priority_need=row["priority_need"],
        phone=row["phone"]
    )
    beneficiaries.append(beneficiary)

donations = []
for idx, row in df_food_items.iterrows():
    donation = Donation(
        donation_id=row["id"],
        date=datetime.strptime(row["date"], "%Y-%m-%d"),
        type_food=row["type"],  # Attention corrigé ici !
        description=row["description"],
        quantity=row["quantity"],
        id_donor=row["donor_id"],
        id_beneficiary=row["id_beneficiary"] if not pd.isna(row["id_beneficiary"]) else None
    )
    donations.append(donation)

transporters = []
for _, row in df_transporters.iterrows():
    transporter = Transporter(
        transporter_id=row["transporter_id"],
        name=row["name"],
        phone=row["phone"],
        email=row["email"]
    )
    transporters.append(transporter)

print("\nDonnées chargées depuis les fichiers !")

ai_system = AI_System(system_id="SYS001")
matched = ai_system.match_donations_by_need_and_priority(donations, beneficiaries)

print("\nRésultats de l'appariement :")
for donation, beneficiary in matched.items():
    print(f"Don {donation.donation_id} ➔ {beneficiary.name}")

print("\nLivraisons effectuées :")
for donation, beneficiary in matched.items():
    random_transporter = random.choice(transporters)
    random_transporter.deliver(donation, beneficiary)
    print(f"Don {donation.donation_id} livré par {random_transporter.name} à {beneficiary.name}")

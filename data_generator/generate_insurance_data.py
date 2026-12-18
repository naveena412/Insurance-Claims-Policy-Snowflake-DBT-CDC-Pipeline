import csv
import os
import random
from datetime import datetime, timedelta

random.seed(42)

DAY1_DIR = os.path.join("raw_data", "day1_initial")
DAY2_DIR = os.path.join("raw_data", "day2_cdc_delta")
os.makedirs(DAY1_DIR, exist_ok=True)
os.makedirs(DAY2_DIR, exist_ok=True)

CITIES = ["Chennai", "Bengaluru", "Coimbatore", "Hyderabad", "Mumbai", "Pune"]
POLICY_TYPES = ["HEALTH", "AUTO", "TERM_LIFE", "HOME"]
CLAIM_TYPES = ["HOSPITALIZATION", "ACCIDENT", "THEFT", "NATURAL_DISASTER", "CRITICAL_ILLNESS"]

# 1. Generate Day 1 Policyholders (50 records)
policyholders = []
for i in range(1, 51):
    ph_id = f"PH-{1000 + i}"
    policyholders.append({
        "policyholder_id": ph_id,
        "full_name": f"Customer_{i}",
        "email": f"customer{i}@example.com",
        "city": random.choice(CITIES),
        "risk_tier": random.choice(["LOW", "MEDIUM", "HIGH"]),
        "kyc_status": "VERIFIED",
        "updated_at": "2026-12-01 09:00:00"
    })

# 2. Generate Day 1 Policies (60 records)
policies = []
for i in range(1, 61):
    pol_id = f"POL-{2000 + i}"
    ph = random.choice(policyholders)
    ptype = random.choice(POLICY_TYPES)
    start_dt = datetime(2026, 1, 1) + timedelta(days=random.randint(0, 180))
    end_dt = start_dt + timedelta(days=365)
    coverage = random.choice([200000, 500000, 1000000, 2500000])
    premium = round(coverage * random.uniform(0.015, 0.035), 2)
    policies.append({
        "policy_id": pol_id,
        "policyholder_id": ph["policyholder_id"],
        "policy_type": ptype,
        "policy_status": "ACTIVE",
        "start_date": start_dt.strftime("%Y-%m-%d"),
        "end_date": end_dt.strftime("%Y-%m-%d"),
        "coverage_limit": coverage,
        "annual_premium": premium,
        "updated_at": "2026-12-01 09:30:00"
    })

# 3. Generate Day 1 Claims (80 records)
claims = []
for i in range(1, 81):
    clm_id = f"CLM-{5000 + i}"
    pol = random.choice(policies)
    pol_start = datetime.strptime(pol["start_date"], "%Y-%m-%d")
    clm_dt = pol_start + timedelta(days=random.randint(5, 120))
    status = random.choice(["OPEN", "IN_REVIEW", "APPROVED", "REJECTED"])
    clm_amt = round(pol["coverage_limit"] * random.uniform(0.05, 0.45), 2)
    approved_amt = clm_amt if status == "APPROVED" else 0.0
    claims.append({
        "claim_id": clm_id,
        "policy_id": pol["policy_id"],
        "claim_type": random.choice(CLAIM_TYPES),
        "claim_date": clm_dt.strftime("%Y-%m-%d"),
        "claim_status": status,
        "claim_amount": clm_amt,
        "approved_amount": approved_amt,
        "updated_at": "2026-12-01 10:00:00"
    })

def write_csv(filepath, rows):
    with open(filepath, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

write_csv(os.path.join(DAY1_DIR, "policyholders_day1.csv"), policyholders)
write_csv(os.path.join(DAY1_DIR, "policies_day1.csv"), policies)
write_csv(os.path.join(DAY1_DIR, "claims_day1.csv"), claims)

# 4. Generate Day 2 CDC Delta Files (Updates + New Inserts + DQ Edge Cases)
ph_day2 = [
    {
        "policyholder_id": "PH-1001",
        "full_name": "Customer_1",
        "email": "customer1@example.com",
        "city": "Bengaluru",
        "risk_tier": "LOW",
        "kyc_status": "VERIFIED",
        "updated_at": "2026-12-02 11:00:00"
    },
    {
        "policyholder_id": "PH-1051",
        "full_name": "Customer_51",
        "email": "customer51@example.com",
        "city": "Chennai",
        "risk_tier": "MEDIUM",
        "kyc_status": "VERIFIED",
        "updated_at": "2026-12-02 11:05:00"
    }
]

pol_day2 = [
    {
        "policy_id": "POL-2061",
        "policyholder_id": "PH-1051",
        "policy_type": "HEALTH",
        "policy_status": "ACTIVE",
        "start_date": "2026-12-02",
        "end_date": "2027-12-01",
        "coverage_limit": 500000,
        "annual_premium": 12500.00,
        "updated_at": "2026-12-02 11:10:00"
    }
]

open_claims = [c for c in claims if c["claim_status"] == "OPEN"][:3]
clm_day2 = []
for c in open_claims:
    updated_c = c.copy()
    updated_c["claim_status"] = "APPROVED"
    updated_c["approved_amount"] = updated_c["claim_amount"]
    updated_c["updated_at"] = "2026-12-02 12:00:00"
    clm_day2.append(updated_c)

clm_day2.append({
    "claim_id": "CLM-5081",
    "policy_id": "POL-2061",
    "claim_type": "HOSPITALIZATION",
    "claim_date": "2026-12-02",
    "claim_status": "APPROVED",
    "claim_amount": 45000.00,
    "approved_amount": 45000.00,
    "updated_at": "2026-12-02 12:15:00"
})

# Duplicate Claim (tests Silver deduplication)
clm_day2.append(clm_day2[-1].copy())

# Data Quality Violation Claim (claim_amount > coverage_limit)
clm_day2.append({
    "claim_id": "CLM-5082",
    "policy_id": "POL-2061",
    "claim_type": "CRITICAL_ILLNESS",
    "claim_date": "2026-12-02",
    "claim_status": "IN_REVIEW",
    "claim_amount": 750000.00,
    "approved_amount": 0.0,
    "updated_at": "2026-12-02 12:20:00"
})

# Orphan Claim (invalid policy_id POL-9999)
clm_day2.append({
    "claim_id": "CLM-5083",
    "policy_id": "POL-9999",
    "claim_type": "ACCIDENT",
    "claim_date": "2026-12-02",
    "claim_status": "OPEN",
    "claim_amount": 18000.00,
    "approved_amount": 0.0,
    "updated_at": "2026-12-02 12:25:00"
})

write_csv(os.path.join(DAY2_DIR, "policyholders_day2.csv"), ph_day2)
write_csv(os.path.join(DAY2_DIR, "policies_day2.csv"), pol_day2)
write_csv(os.path.join(DAY2_DIR, "claims_day2.csv"), clm_day2)

print("SUCCESS: All 6 CSV files generated!")
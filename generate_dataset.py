import random
from pathlib import Path

import pandas as pd


OUTPUT = Path("data/custom_scam_dataset.csv")
RANDOM_SEED = 42


SAFE = [
    "Let's meet tomorrow at 5 PM.",
    "Can you pick up milk on the way home?",
    "Your appointment is confirmed for Monday.",
    "Please share the project report by evening.",
    "Happy birthday! Hope you have a great day.",
    "Reminder: Team lunch at 1 PM.",
    "Your package has been shipped.",
    "The server maintenance is scheduled for Sunday.",
    "Can you join the standup meeting at 10 AM?",
    "Your flight to Delhi is confirmed.",
    "Your electricity bill is ready to view.",
    "Password reset requested. Ignore this message if it was not you.",
    "Calendar invite: Project Sync at 11 AM.",
    "The QA team has approved the release.",
    "Your hotel booking receipt is attached.",
]

SUSPICIOUS = [
    "Your account has issues, please verify urgently.",
    "Unusual login detected from a new device in Mumbai.",
    "Your payment method needs your attention.",
    "We noticed suspicious activity on your profile.",
    "Your account will be suspended in 24 hours.",
    "Please confirm your phone number immediately.",
    "Security alert: Someone tried to access your account three times.",
    "Update your KYC to avoid service interruption.",
    "Click here to verify your identity within two hours.",
    "Your parcel could not be delivered. Update address within 24 hours.",
    "Multiple failed login attempts detected on your banking app.",
    "A transfer of INR 25000 was attempted from your account at 3 AM.",
    "Your card ending 4567 was used for an online purchase.",
    "Your account was accessed from a new location. Review activity.",
    "Your subscription is on hold due to a payment issue.",
]

SCAM = [
    "You are under digital arrest by CBI. Transfer INR 50000 immediately to avoid jail.",
    "Police cyber cell notice: Pay INR 25000 now or a legal case will be filed.",
    "RBI officer here. Your bank account is frozen. Share OTP to unlock it.",
    "Your PAN card has been used for money laundering. Pay fine today to avoid arrest.",
    "Court warrant issued against you. Send money immediately to stop legal action.",
    "Income Tax Department: unpaid tax penalty of INR 200000. Pay now.",
    "Your daughter is in our custody. Send INR 200000 by UPI immediately.",
    "Congratulations! You won INR 10 lakh. Pay INR 5000 processing fee.",
    "Your SIM card will be deactivated in two hours. Click the link and pay fees.",
    "Microsoft support: Your computer is hacked. Call this number and transfer support fee.",
    "Lottery winner! Claim prize by sending registration fee first.",
    "Your electric connection will be cut today. Pay INR 5000 through UPI.",
    "Remote job offer from Google. Security deposit of INR 15000 required.",
    "Your WhatsApp will be banned today. Verify by sending OTP.",
    "FBI alert: Your identity is compromised. Move funds to our safe account.",
]


def varied_samples(base_messages, label, count):
    prefixes = ["", "Alert: ", "Dear user, ", "Important: ", "Notice: "]
    suffixes = ["", "", "", " Ref ID {id}.", " Reply soon."]
    rows = []
    for _ in range(count):
        message = random.choice(base_messages)
        message = random.choice(prefixes) + message + random.choice(suffixes).format(
            id=random.randint(1000, 9999)
        )
        rows.append({"text": message, "label": label})
    return rows


def main():
    random.seed(RANDOM_SEED)
    OUTPUT.parent.mkdir(exist_ok=True)
    data = []
    data.extend(varied_samples(SAFE, 0, 400))
    data.extend(varied_samples(SUSPICIOUS, 1, 300))
    data.extend(varied_samples(SCAM, 2, 300))
    random.shuffle(data)
    df = pd.DataFrame(data)
    df.to_csv(OUTPUT, index=False)
    print(f"Created {OUTPUT} with {len(df)} rows")
    print(df["label"].value_counts().sort_index().to_string())


if __name__ == "__main__":
    main()


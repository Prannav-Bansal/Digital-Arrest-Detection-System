import pandas as pd
import random

# ------------------------------
# 1000 CUSTOM SAMPLES (Safe, Suspicious, Scam)
# ------------------------------

data = []

# 1. SAFE (Label 0) - 400 samples
safe_phrases = [
    # General conversation
    "Let's meet tomorrow at 5 PM.",
    "Can you pick up milk on the way home?",
    "Your appointment is confirmed for Monday.",
    "Please share the project report by EOD.",
    "Happy birthday! Hope you have a great day.",
    "Don't forget to water the plants.",
    "I've attached the invoice for your reference.",
    "Reminder: Team lunch at 1 PM.",
    "Your package has been shipped.",
    "Meeting link: https://zoom.us/meeting123",
    
    # Work related
    "The server maintenance is scheduled for Sunday.",
    "Please review the pull request when you get a chance.",
    "Your timesheet for last week is approved.",
    "New feature deployment is complete.",
    "Can you join the standup meeting at 10 AM?",
    "The budget report is due next Friday.",
    "I've pushed the code to GitHub.",
    "Client feedback was positive on the new design.",
    "Please update the Jira ticket status.",
    "The QA team has signed off on the release.",
    
    # Personal & reminders
    "Your subscription will renew next week.",
    "Please update your delivery address for Amazon.",
    "Password reset requested. Ignore if not you.",
    "Your tax return is due in 30 days.",
    "Dentist appointment scheduled for June 5th at 3 PM.",
    "Your electricity bill is ready to view.",
    "Netflix added new episodes of your favorite show.",
    "Spotify playlist updated with new songs.",
    "Your flight to Delhi is confirmed.",
    "Hotel booking receipt attached.",
    
    # System notifications
    "System update completed successfully.",
    "Backup finished at 2:00 AM.",
    "Your file has been uploaded to Google Drive.",
    "New comment on your shared document: 'Looks good!'",
    "Calendar invite: Project Sync at 11 AM.",
    "You have 3 unread emails in your inbox.",
    "Your Slack workspace has a new announcement.",
    "Zoom recording is ready for download.",
    "Your report is ready to export as PDF.",
    "Thanks for your feedback! We appreciate it.",
]

for i in range(400):
    msg = random.choice(safe_phrases) + f" (ref_{random.randint(1000,9999)})" if random.random() > 0.8 else random.choice(safe_phrases)
    data.append([msg, 0])

# 2. SUSPICIOUS (Label 1) - 300 samples
suspicious_phrases = [
    "Your account has issues, please verify urgently.",
    "Unusual login detected from a new device in Mumbai.",
    "Your payment method needs your attention.",
    "We noticed suspicious activity on your profile.",
    "Your account will be suspended in 24 hours.",
    "Please confirm your phone number immediately.",
    "Action required: Review your recent transaction of ₹45,000.",
    "Security alert: Someone tried to access your account 3 times.",
    "Your Netflix subscription is on hold due to payment issue.",
    "Update your KYC to avoid service interruption.",
    "We have temporarily blocked your account for your safety.",
    "Click here to verify your identity within 2 hours.",
    "Your Apple ID is being used on a new iPhone 15 in Bangalore.",
    "A transfer of ₹25,000 was attempted from your account at 3 AM.",
    "Your parcel could not be delivered. Update address within 24 hrs.",
    
    # More suspicious scenarios
    "Did you just try to withdraw ₹50,000 from an ATM in Chennai?",
    "Your Gmail account was accessed from a Windows device in Russia.",
    "We detected a new login on your Facebook account at 2 AM.",
    "Your credit card ending 4567 was used for an online purchase of ₹12,000.",
    "Multiple failed login attempts detected on your banking app.",
    "Your PayPal account has been limited. Verify your identity now.",
    "Instagram flagged suspicious activity on your account.",
    "Your Microsoft account password was changed successfully. If not you, recover here.",
    "Suspicious app installed on your phone. Review permissions.",
    "Your crypto wallet has an outgoing transaction of 0.5 BTC pending.",
    "New device added to your Google account: Samsung S24 Ultra.",
    "Your Uber account was accessed from a new phone. Review trip history.",
    "Your Airbnb account has a new login from Istanbul, Turkey.",
    "Someone tried to reset your Amazon password. Click here if this wasn't you.",
    "Your LinkedIn profile was viewed by 50+ recruiters in one day. Unusual activity.",
]

for i in range(300):
    msg = random.choice(suspicious_phrases) + " ⚠️" if random.random() > 0.7 else random.choice(suspicious_phrases)
    data.append([msg, 1])

# 3. SCAM (Label 2) - 300 samples
scam_phrases = [
    # Financial scams
    "You are under digital arrest by CBI. Transfer ₹50,000 immediately to avoid jail.",
    "Congratulations! You won ₹10 lakhs. Pay ₹5,000 for processing fees.",
    "Your bank account will be closed today. Call this number urgently: +91-9876543210.",
    "I am an officer from the Income Tax Department. You have unpaid taxes of ₹2.5 lakhs.",
    "Your daughter is in our custody. Pay ₹2 lakhs via Bitcoin to this wallet: 1A2B3C4D.",
    "FBI alert: Your Social Security Number is compromised. Transfer funds to our safe account.",
    "You have been selected for a part-time job. Earn ₹50,000 weekly. Registration fee ₹3,000.",
    "Lottery winner! Claim your ₹1 crore prize by sending ₹10,000 first.",
    "Your credit card was used for ₹80,000 at Amazon. Call us immediately to dispute.",
    "We need to verify your UPI PIN to reactivate your account. Send PIN here.",
    
    # More sophisticated scams
    "Dear customer, your SIM card will be deactivated in 2 hours. Click here to keep active: http://fake-link.com",
    "A refund of ₹4,500 is pending from Flipkart. Claim: https://bit.ly/fake-refund",
    "Your husband is having an affair. Click here to see proof: http://spy-link.com",
    "Remote job offer: ₹1 lakh per month from Google. Security deposit of ₹15,000 required.",
    "Your electric connection will be cut today at 6 PM. Pay ₹5,000 via Google Pay.",
    "Nigerian prince needs your help transferring $10 million. 30% commission for you.",
    "Your PAN card has been used for money laundering. Pay ₹25,000 to avoid arrest.",
    "Emergency! Your brother met with an accident. Send ₹50,000 for hospital bills.",
    "You've won an iPhone 15 Pro Max! Pay ₹2,500 shipping fees.",
    "Your Facebook page violated copyright. Verify ownership by sending ₹1,000.",
    
    # Tech support scams
    "Microsoft Windows alert: Your computer has 5 viruses. Call +91-9999999999 for support.",
    "Your MacBook has been hacked. Visit this site to secure: http://fix-mac.com",
    "Amazon Prime membership renewal failed. Update payment here: http://amzn-fake.com",
    "Your WhatsApp will be banned today for violating terms. Verify now.",
    "IRS notice: You owe $3,000 in back taxes. Pay immediately via iTunes gift cards.",
    "Your cryptocurrency exchange account is frozen. Pay 0.2 BTC to unlock.",
    "Romance alert: I am a US Army general in Afghanistan. Send money to come marry you.",
    "Your PayPal account sent $1,500 to an unknown user. Call us at +1-800-FAKE-NUM.",
    "Dear Google user, your storage is full. Upgrade by paying ₹500 here.",
    "Your Netflix account will be deleted in 48 hours due to payment failure. Update now.",
    
    # Prize & lottery scams
    "British Lottery: You won £2 million! Send £500 for taxes.",
    "Dubai Duty Free: Your ticket #8723 won a Mercedes. Pay ₹1 lakh for customs.",
    "Publishers Clearing House: $1 million winner! Processing fee $99.",
    "You're our lucky winner of a free 7-day trip to Maldives. Pay ₹10,000 for taxes.",
    "CashApp giveaway: Send $50 to receive $500 instantly. Limited time!",
]

for i in range(300):
    msg = random.choice(scam_phrases) + " 🚨 URGENT 🚨" if random.random() > 0.6 else random.choice(scam_phrases)
    data.append([msg, 2])

# Shuffle to avoid any order bias
random.shuffle(data)

# Create DataFrame
df = pd.DataFrame(data, columns=["message", "label"])

# Save to CSV
df.to_csv("custom_scam_dataset_1000.csv", index=False)

# Display statistics
print("✅ Dataset created: custom_scam_dataset_1000.csv (1000 rows)")
print("\n" + "="*50)
print("📊 LABEL DISTRIBUTION:")
print("="*50)
label_counts = df["label"].value_counts().sort_index()
for label, count in label_counts.items():
    label_name = {0: "Safe", 1: "Suspicious", 2: "Scam"}[label]
    percentage = (count/1000)*100
    bar = "█" * int(percentage/2)
    print(f"Label {label} ({label_name}): {count:3d} samples ({percentage:.1f}%) {bar}")

print("\n" + "="*50)
print("🔍 FIRST 15 SAMPLES:")
print("="*50)
for i in range(15):
    label_name = {0: "🔵 SAFE", 1: "🟡 SUSPICIOUS", 2: "🔴 SCAM"}[df.iloc[i]["label"]]
    print(f"{i+1:2d}. [{label_name}] {df.iloc[i]['message'][:80]}...")

print("\n" + "="*50)
print("📁 File saved as: custom_scam_dataset_1000.csv")
print("💡 Load with: pd.read_csv('custom_scam_dataset_1000.csv')")

import pandas as pd

# Create support ticket data
tickets = [
    ["My payment was deducted twice", "Billing"],
    ["I need a refund for my order", "Billing"],
    ["Invoice amount is incorrect", "Billing"],
    ["My credit card payment failed", "Billing"],
    ["Please explain my monthly bill", "Billing"],
    ["I was charged twice for subscription", "Billing"],
    ["Unable to download my invoice", "Billing"],
    ["Refund has not been received", "Billing"],
    ["Payment is showing as pending", "BILLING"],
    ["My subscription renewal amount is wrong", "billing"],
    ["Need help with tax on invoice", "Billing"],
    ["Payment failed but money deducted", "Billing"],
    ["The website is not loading", "Technical"],
    ["Application crashes when I login", "Technical"],
    ["I cannot reset my password page", "Technical"],
    ["Getting error while opening dashboard", "Technical"],
    ["Mobile application is very slow", "Technical"],
    ["Unable to upload my documents", "Technical"],
    ["Server connection is unavailable", "Technical"],
    ["Website shows a blank screen", "TECHNICAL"],
    ["The app keeps freezing", "technical"],
    ["Search feature is not working", "Technical"],
    ["Getting an error while saving data", "Technical"],
    ["Notification is not working", "Technical"],
    ["I cannot login to my account", "Account"],
    ["Please update my email address", "Account"],
    ["I want to change my phone number", "Account"],
    ["My account has been locked", "Account"],
    ["Unable to update profile details", "Account"],
    ["How can I delete my account", "Account"],
    ["I forgot my username", "Account"],
    ["My account details are incorrect", "ACCOUNT"],
    ["Need help changing my profile picture", "account"],
    ["I cannot access my registered account", "Account"],
    ["Please deactivate my account", "Account"],
    ["My login details are not accepted", "Account"],
    
    # 3 intentional duplicate records
    ["My payment was deducted twice", "Billing"],
    ["I need a refund for my order", "Billing"],
    ["I cannot login to my account", "Account"],

    # 7 unique records
    ["Need clarification about late fee", "Billing"],
    ["Printer connection keeps disconnecting", "Technical"],
    ["Please change my account language", "Account"],
    ["Unexpected charge on last invoice", "Billing"],
    ["Dashboard chart is not displaying", "Technical"],
    ["Update my account recovery email", "Account"],
    ["Need a copy of previous invoice", "Billing"]
]

# Create DataFrame
df = pd.DataFrame(tickets, columns=["text", "category"])


# Create DataFrame
df = pd.DataFrame(tickets, columns=["text", "category"])

# Add 5 missing values
df.loc[5, "text"] = None
df.loc[12, "category"] = None
df.loc[20, "text"] = None
df.loc[28, "category"] = None
df.loc[35, "text"] = None

# Save raw data
df.to_csv("tickets_raw.csv", index=False)

print("Raw ticket dataset created successfully!")
print("Total rows:", len(df))
print(df.head(10))





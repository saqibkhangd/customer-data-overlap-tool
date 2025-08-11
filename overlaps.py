import pandas as pd

# ================================================
# Customer Data Overlap Detection Tool
# -----------------------------------------------
# Compares a BASE dataset with 
# a SECONDARY dataset to 
# identify overlapping entries by Phone, Email, and Address.
# ================================================

# ====== STEP 1: File paths ======
base_file = "primary.csv"       # The primary dataset 
compare_file = "secondary.csv" # The secondary dataset to compare

# ====== STEP 2: Load datasets ======
df_base = pd.read_csv(base_file)
df_compare = pd.read_csv(compare_file)

# Debug: Show column names for quick verification
print("Base  columns:", list(df_base.columns))
print("Compare columns:", list(df_compare.columns))

# ====== STEP 3: PHONE overlaps ======
phone_overlap = set(df_base["Cleaned Phone"]) & set(df_compare["Clean Phone"])
overlap_phones_df = df_compare[df_compare["Clean Phone"].isin(phone_overlap)]
overlap_phones_df.to_csv("overlap_phones.csv", index=False)

# ====== STEP 4: EMAIL overlaps (ignore blanks, case-insensitive) ======
base_emails = set(df_base["Cleaned Email"].dropna().str.strip().str.lower())
compare_emails = set(df_compare["Cleaned Email"].dropna().str.strip().str.lower())

email_overlap = base_emails & compare_emails
overlap_emails_df = df_compare[df_compare["Cleaned Email"].str.strip().str.lower().isin(email_overlap)]
overlap_emails_df.to_csv("overlap_emails.csv", index=False)

# ====== STEP 5: ADDRESS overlaps (case-insensitive) ======
base_addresses = set(df_base["Cleaned Address"].dropna().str.strip().str.lower())
compare_addresses = set(df_compare["Clean Address"].dropna().str.strip().str.lower())

address_overlap = base_addresses & compare_addresses
overlap_addresses_df = df_compare[df_compare["Clean Address"].str.strip().str.lower().isin(address_overlap)]
overlap_addresses_df.to_csv("overlap_addresses.csv", index=False)

# ====== Output ======
print("Overlap reports generated:")
print(f" - Phone overlaps: {len(overlap_phones_df)} entries saved to overlap_phones.csv")
print(f" - Email overlaps: {len(overlap_emails_df)} entries saved to overlap_emails.csv")
print(f" - Address overlaps: {len(overlap_addresses_df)} entries saved to overlap_addresses.csv")

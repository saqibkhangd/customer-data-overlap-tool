# customer-data-overlap-tool
### **Customer Data Overlap Detection Tool**

**Project Overview**

This Python-based tool identifies **overlapping customer records** between **Shopify** (customer export) and **Dispatch Track** (customer prioritized) datasets.  
Overlaps are found based on:
- 📞 **Phone numbers**  
- 📧 **Email addresses**  
- 🏠 **Postal addresses**  

The script performs **data cleaning**, **case-insensitive matching**, and generates separate CSV reports for each type of overlap.

## **Features**

- **Phone Number Matching** – Identifies customers with matching phone numbers in both datasets.
- **Email Matching** – Case-insensitive matching, ignoring blanks.
- **Address Matching** – Case-insensitive and whitespace-trimmed matching.
- **Data Cleaning** – Removes extra spaces, normalizes text case, and skips missing values.
- **Automated CSV Reports** – Saves overlap results in separate files.

---

## Tech Stack
- **Language:** Python 
- **Libraries:** Pandas, NumPy
- **File Formats:** CSV

---

## 📝 Example Workflow
1. Place both CSV files in the same folder as the script.
2. Run the Python script:
   ```bash
   python overlaps.py


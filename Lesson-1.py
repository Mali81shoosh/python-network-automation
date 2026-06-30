import openpyxl

# 1. Load the Excel file from your folder
workbook = openpyxl.load_workbook("network_inventory.xlsx")

# 2. Select the specific sheet tab named "Devices"
sheet = workbook["Devices"]

print("📊 Extracting data rows from Excel...")
print("---------------------------------------")

# 3. Loop through rows starting from row 2 (skipping the headers on row 1)
# min_row=2 means start on row 2. values_only=True gives us raw data instead of excel cell codes.
for row in sheet.iter_rows(min_row=2, values_only=True):
    # 'row' returns a collection of the columns in that specific row: (Hostname, IP, Vendor)
    device_name = row[0]
    device_ip = row[1]
    vendor_type = row[2]
    
       

    print(f"Device: {device_name:<16} | IP: {device_ip:<12} | Vendor: {vendor_type}")

    if vendor_type == "Huawei":
        print(f"⚠️ Attention: {device_name} requires a Huawei-specific login method.")
    else:
        print(f"✅ Standard script will apply to {device_name}.")
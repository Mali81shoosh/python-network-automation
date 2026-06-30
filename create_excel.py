import openpyxl

# Create a blank excel workbook
wb = openpyxl.Workbook()
sheet = wb.active
sheet.title = "Devices"

# Add headers and data rows
sheet.append(["Hostname", "IP_Address", "Vendor"])
sheet.append(["Riyadh-Core-01", "10.1.1.50", "Cisco"])
sheet.append(["Jeddah-Edge-02", "10.2.2.88", "Huawei"])
sheet.append(["Dammam-BGP-03", "10.3.3.12", "Cisco"])

# Save it to your workspace folder
wb.save("network_inventory.xlsx")
print("📁 Mock file 'network_inventory.xlsx' created successfully!")
import openpyxl
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException

# 1. Load your inventory from Excel
workbook = openpyxl.load_workbook("network_inventory.xlsx")
sheet = workbook["Devices"]

print("🚀 Starting Enterprise Mass Backup Pipeline...")
print("-----------------------------------------------")

# 2. Loop through our spreadsheet rows
for row in sheet.iter_rows(min_row=2, values_only=True):
    device_name = row[0]
    device_ip = row[1]
    vendor_type = row[2]
    
    # Map the Excel vendor names to Netmiko's official device type codes
    # Netmiko needs to know if it's talking to 'cisco_ios' or 'huawei' to use the right commands
    if vendor_type == "Cisco":
        netmiko_type = "cisco_ios"
    elif vendor_type == "Huawei":
        netmiko_type = "huawei"
    else:
        print(f"⏩ Skipping {device_name}: Unknown vendor type '{vendor_type}'")
        continue # Moves directly to the next row in Excel
        
    # 3. Dynamically construct the connection credentials dictionary for this specific row
    device_credentials = {
        "device_type": netmiko_type,
        "host": device_ip,
        "username": "admin_backup",
        "password": "SecurePassword123", # In real life, you'd pull this securely
    }
    
    print(f"Connecting to {device_name} ({device_ip}) via SSH...")
    
    # 4. Attempt connection with professional error trapping
    try:
        # Note: This line would actively try to SSH to the IP address.
        # Since these are mock IPs, it will eventually hit a timeout exception below, which is exactly what we want to test!
        with ConnectHandler(**device_credentials) as net_connect:
            print(f"🔐 Logged in successfully to {device_name}. Executing backup...")
            config = net_connect.send_command("show running-config")
            
            # Save configuration string to a text file named after the device
            with open(f"{device_name}_backup.txt", "w") as backup_file:
                backup_file.write(config)
            print(f"💾 Saved backup for {device_name} successfully.")
            
    except NetmikoTimeoutException:
        print(f"❌ ERROR: Connection timed out to {device_name} ({device_ip}). Device down!")
    except NetmikoAuthenticationException:
        print(f"❌ ERROR: Invalid credentials for {device_name}.")
    print("-" * 47)
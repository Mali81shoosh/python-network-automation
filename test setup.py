import sys
import requests
import netmiko

print("--- ENVIRONMENT CHECK ---")
print(f"Python Version: {sys.version.split()[0]}")
print(f"Netmiko Library: Installed successfully (v{netmiko.__version__})")
print(f"Requests Library: Installed successfully (v{requests.__version__})")
print("-------------------------")
print("🚀 Your automation environment is 100% ready!")
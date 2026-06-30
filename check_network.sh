#!/bin/bash

# Define an array of IP addresses to check
DEVICES=("10.1.1.50" "8.8.8.8" "10.3.3.12")

echo "======================================="
echo " Starting Network Connectivity Check... "
echo "======================================="

# Loop through each IP in the list
for IP in "${DEVICES[@]}"
do
    echo "Pinging $IP..."
    
    # Ping the IP once, wait max 2 seconds
    if ping -n 1 -w 2000 "$IP" > /dev/null 2>&1; then
        echo "✅ SUCCESS: $IP is reachable."
    else
        echo "❌ ERROR: $IP is down or unreachable!"
    fi
    echo "---------------------------------------"
done


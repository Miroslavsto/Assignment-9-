
import requests
import json

# Replace with your VirusTotal API key
API_KEY = "your_api_key_here"

def check_hash(hash_value):
    url = f"https://www.virustotal.com/api/v3/files/{hash_value}"
    headers = {"x-apikey": API_KEY}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        result = response.json()
        print("\nVirusTotal Report for Hash:")
        print(json.dumps(result, indent=4))  # Pretty print JSON
    else:
        print(f"Error {response.status_code}: {response.text}")

def check_ip(ip_address):
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_address}"
    headers = {"x-apikey": API_KEY}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        result = response.json()
        print("\nVirusTotal Report for IP:")
        print(json.dumps(result, indent=4))  # Pretty print JSON
    else:
        print(f"Error {response.status_code}: {response.text}")

def main():
    user_input = input("Enter a file hash (MD5, SHA1, SHA256) or an IP address: ").strip()
    
    # Determine if input is hash or IP
    if all(c in "0123456789abcdefABCDEF" for c in user_input) and len(user_input) in [32, 40, 64]:
        check_hash(user_input)
    else:
        check_ip(user_input)

if __name__ == "__main__":
    main()

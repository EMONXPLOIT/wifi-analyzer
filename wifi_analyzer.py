import subprocess
import platform
import sys

# টার্মিনাল কালার কোড
GREEN = "\033[92m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"

def banner():
    print(f"{CYAN}{BOLD}")
    print("======================================================")
    print("           EMON ROOTX - WIFI ANALYSIS TOOL            ")
    print("======================================================")
    print(f"{RESET}")

def get_wifi_profiles():
    try:
        cmd = "netsh wlan show profiles"
        result = subprocess.check_output(cmd, shell=True).decode('cp1252', errors='ignore')
        profiles = [line.split(":")[1].strip() for line in result.split('\n') if "All User Profile" in line]
        return profiles
    except:
        return []

def get_password(profile):
    try:
        cmd = f'netsh wlan show profile name="{profile}" key=clear'
        result = subprocess.check_output(cmd, shell=True).decode('cp1252', errors='ignore')
        password = [line.split(":")[1].strip() for line in result.split('\n') if "Key Content" in line]
        return password[0] if password else "Not Found"
    except:
        return "Protected"

def main():
    if platform.system() != "Windows":
        print(f"{GREEN}[!] This tool requires a Windows system.{RESET}")
        sys.exit()
    
    banner()
    profiles = get_wifi_profiles()
    
    if not profiles:
        print(f"{GREEN}[!] No Wi-Fi profiles found.{RESET}")
        return

    for i, profile in enumerate(profiles, 1):
        print(f"{GREEN}[{i}]{RESET} {profile}")

    choice = input(f"\n{CYAN}[?] Select index (or 'a' for all): {RESET}").lower()

    if choice == 'a':
        print(f"\n{BOLD}{'SSID':<30} | {'PASSWORD'}{RESET}")
        print("-" * 45)
        for profile in profiles:
            print(f"{profile:<30} | {get_password(profile)}")
    elif choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(profiles):
            print(f"\n{GREEN}[*]{RESET} SSID: {profiles[idx]}")
            print(f"{GREEN}[*]{RESET} Password: {get_password(profiles[idx])}")

if __name__ == "__main__":
    main()
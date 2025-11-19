#An Automated Nmap Script/Scanner🔍
import os 
banner = os.system("figlet -f slant Speed Scan")
target = input("Please enter the target website\nExample 'google.com'\n>>> ")

def ping_scan():
    return os.system(f"nmap -sn {target}")

def syn_scan():
    return os.system(f"nmap -sS {target}")

def udp_scan():
    return os.system(f"nmap -sU {target}")

def service_version_detection():
    return os.system(f"nmap -sV {target}")

def operating_system_detection():
    return os.system(f"nmap -O {target}")

def aggresive_scan():
    return os.system(f"nmap -A {target}")

def null_scan():
    return os.system(f"nmap -sN {target}")

def fin_scan():
    return os.system(f"nmap -sF {target}")

def xmas_scan():
    return os.system(f"nmap -sX {target}")

def ack_scan():
    return os.system(f"nmap -sA {target}")

def window_scan():
    return os.system(f"nmap -sW {target}")

while True:
    print("\n=== Automated Nmap Scanner ===")
    print("1. Ping Scan")
    print("   Quickly identify live hosts without scanning for open ports.\n")
    print("2. SYN Scan")
    print("   Half-Open Scan (Stealth Scan).\n")
    print("3. UDP Scan")
    print("   Scan for open UDP ports.\n")
    print("4. Service Version Detection Scan")
    print("   Identify versions of services running on open ports.\n")
    print("5. Operating System Detection Scan")
    print("   Identify the operating system of the target.\n")
    print("6. Aggressive Scan")
    print("   Includes OS Detection, Version Detection, Script Scanning, and Traceroute\n")
    print("7. NULL Scan(Stealth)")
    print("   Good against older systems or poorly configured firewalls.\n")
    print("8. FIN Scan(Stealth)")
    print("   Works well for evading filters that only look for SYN packets.\n")
    print("9. XMAS Scan(Stealth)")
    print("   Useful when SYN scans are filtered.\n")
    print("10. ACK Scan(Stealth)(Firewall Bypass Scan)")
    print("   Very effective against stateful firewalls.\n")
    print("11. Window Scan(Stealth")
    print("   Often slips under the radar since the packets look legitimate\n")
    print("12. Quit\n")

    options = input("Choose an option >>> ")

    try:
        options = int(options)
        if options < 1 or options > 12:
            print("\n❌ Please select a valid option.\n")
        else:
            if options == 1:
                ping_scan()
            elif options == 2:
                syn_scan()
            elif options == 3:
                udp_scan()
            elif options == 4:
                service_version_detection()
            elif options == 5:
                operating_system_detection()
            elif options == 6:
                aggresive_scan()
            elif(options == 7):
                null_scan()
            elif(options == 8):
                fin_scan()
            elif (options == 9):
                xmas_scan()
            elif (options == 10):
                ack_scan()
            elif (options == 11):
                window_scan()
            elif options == 12:
                print("\nGoodbye!")
                break
    except ValueError:
        print("\n❌ Invalid Input. Enter a number.\n")


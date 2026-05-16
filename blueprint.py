import sys
import os
import time
import random

# --- THE DIGITAL LEDGER ---
citizens_database = {
 "yusuf@cloud.com": {"name": "Yusuf Saoban", "mode": "Hybrid","password": "password123"},
 "yusuf@gmail.com": {"name": "Yusuf Saoban", "mode": "Hybrid","password": "password456"},
 "08012345678": {"name": "Saoban Ayomide", "mode": "Seller", "password": "my_secure_pass"},
 "GOOGLE_12345": {"name": "Yusuf (Google)","mode": "Buyer"}  # OAuth accounts don't need app passwords
}


def initiate_login_activity():

   # PHASE 1: The Center Stage (Simulating RAM LOAD)
    os.system('clear')
    print ("\n\n\n\n\n\n\n\n")
    print ("               Quicktrade")
   #Pushes logo to the absolute middle of the screen

    print ("     Commerce. Proximity. Persistent.")
   # Simulate the phone RAM processing (waits between 1.5 to 3.5 seconds dynamically)
    ram_wait = random.uniform(1.5, 3.5)
    time.sleep(ram_wait)
   # PHASE 2: The Slide up
    os.system('clear')
    print ("\n\n")   #Logo is now "almost top"
    print ("              Quicktrade")


    print ("     Commerce. Proximity. Persistent.")
    print ("\n" + "="*50 + "\n")


    # PHASE 3: The "Fade In" of the Login Tabs
    time.sleep(0.6)

    print ("1. Login with Email/Phone ")

    time.sleep(0.1)  #Cascading fade effect

    print ("2. Continue with Google (OAuth 2.0)")
    time.sleep(0.1)

    print ("3. Continue with Apple (OAuth 2.0)")
    time.sleep(0.1)

    print ("4. Sign Up")

    choice = input("\nSelect entry method (1/2/3/4): ")
    return choice

def process_login(choice):
    current_time = time.time()
    user_data = None    #Grab current time in seconds

    #----------------------------------------------
    # GATE 1: EMAIL / PHONE WITH PASSWORD REQUIREMENT
    #----------------------------------------------

    if choice == "1":
        identifier = input("Enter Email or Phone Number: ")
        if  identifier in citizens_database:
            user_data = citizens_database[identifier]
    # prompt for password
            input_password = input("Enter your Password: ")
        if input_password != user_data.get("Password"):
            print ("\n[SYSTEM ACCESS QUARANTINED] Invalid Credentials.")
            return None
        else:
            print (f"\n[SYSTEM] Welcome back, {user_data['name']}!")
            print ("\n[SYSTEM] Quick Account not found.  Redirecting to option 4 (Sign Up)...")
    elif choice in ["2", "3"]:
        provider = "Google" if choice == "2" else "Apple"
        print (f"\n[OAUTH 2.0] Connecting to secure {provider} handshake...")
        time.sleep(1.2)
    # Simulated OAuth Token Return Data
        oauth_id = f"{provider.upper()}_NEW_USER_{random.randint(1000,9999)}"

    # Quick registration logic: Inject straight into the database instantly
        citizens_database[oauth_id] = { "name": f"Quick {provider} User", "mode": "Buyer"}
        print (f"[SYSTEM] Quick Registration Complete via, {provider}!")
    elif choice == "4":
        print ("\n--- CREATE YOUR QUICKTRADE ACCOUNT ---")

        new_id = input("Enter Email or Phone Number for registration: ")
        new_name = input("Enter your  first name: ")
        new_name = input("Enter your surname: ")
        new_password = input("Create a secure password: ")
    # Save credentials directly into the database
        citizens_database[new_id] = {"name": new_name, "mode": "Buyer", "password": "new_password"}
        print (f"\n[SYSTEM] Registration Successful! Welcome to Quicktrade, {new_name}. ")
    else:
        print ("invalid credentials")
        return None
choice = initiate_login_activity()
process_login(choice)











 









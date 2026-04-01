# MAIN MENU 
def ivr_menu():
    print("\n--- Main Menu ---")
    print("1. Mobile Services")
    print("2. Internet Services")
    print("3. TV & OTT Services")
    print("4. Customer Support")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        mobile_services()

    elif choice == "2":
        internet_services()

    elif choice == "3":
        tv_ott_services()

    elif choice == "4":
        print("Connecting to Customer Support...")

    elif choice == "5":
        print("Exiting...")
        return

    else:
        print("Invalid choice")

    ivr_menu()


#  MOBILE 
def mobile_services():
    print("\n--- Mobile Services ---")
    print("1. Prepaid")
    print("2. Postpaid")
    print("3. Back")
    print("4. Back to mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        prepaid_menu()

    elif choice == "2":
        postpaid_menu()

    elif choice == "3":
        return
    elif choice == "4":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    mobile_services()


#  PREPAID 
def prepaid_menu():
    print("\n--- Prepaid Menu ---")
    print("1. Balance Inquiry")
    print("2. Recharge")
    print("3. Data Plans")
    print("4. Back to Mobile")
    print("5. Back to Main Menu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Balance: ₹100")

    elif choice == "2":
        recharge_menu()

    elif choice == "3":
        data_plans()

    elif choice == "4":
        return

    elif choice == "5":
        ivr_menu()
        return

    else:
        print("Invalid choice")

    prepaid_menu()


#  RECHARGE 
def recharge_menu():
    print("\n--- Recharge ---")
    print("1. Credit Card")
    print("2. UPI")
    print("3. Recharge History")
    print("4. Back to Prepaid")
    print("5. Back to Main Menu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Recharge via Credit Card")

    elif choice == "2":
        print("Recharge via UPI")

    elif choice == "3":
        print("Recharge History")

    elif choice == "4":
        return

    elif choice == "5":
        ivr_menu()
        return

    else:
        print("Invalid choice")

    recharge_menu()


# DATA PLANS
def data_plans():
    print("\n--- Data Plans ---")
    print("1. 1GB/day")
    print("2. 2GB/day")
    print("3. Unlimited")
    print("4. Back to Prepaid")
    print("5. Back to Main Menu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("1GB/day selected")

    elif choice == "2":
        print("2GB/day selected")

    elif choice == "3":
        print("Unlimited selected")

    elif choice == "4":
        return

    elif choice == "5":
        ivr_menu()
        return

    else:
        print("Invalid choice")

    data_plans()


#  POstpaid
def postpaid_menu():
    print("\n--- Postpaid ---")
    print("1. Current Bill")
    print("2. Bill Payment")
    print("3. Plan Upgrade")
    print("4. Back to Mobile")
    print("5. Back to Main Menu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Your bill is ₹999")

    elif choice == "2":
        bill_payment()

    elif choice == "3":
        plan_upgrade()

    elif choice == "4":
        return

    elif choice == "5":
        ivr_menu()
        return

    else:
        print("Invalid choice")

    postpaid_menu()


def bill_payment():
    print("\n--- Bill Payment ---")
    print("1. NetBanking")
    print("2. Wallet")
    print("3. Back to Postpaid")
    print("4. Back to Main Menu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Paid via NetBanking")

    elif choice == "2":
        print("Paid via Wallet")

    elif choice == "3":
        return

    elif choice == "4":
        ivr_menu()
        return

    else:
        print("Invalid choice")

    bill_payment()


def plan_upgrade():
    print("\n--- Plan Upgrade ---")
    print("1. Silver → Gold")
    print("2. Gold → Platinum")
    print("3. Back to Postpaid")
    print("4. Back to Main Menu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Upgraded to Gold")

    elif choice == "2":
        print("Upgraded to Platinum")

    elif choice == "3":
        return

    elif choice == "4":
        ivr_menu()
        return

    else:
        print("Invalid choice")

    plan_upgrade()


# INTERNET 
def internet_services():
    print("\n--- Internet Services ---")
    print("1. Broadband")
    print("2. Fiber")
    print("3. Back")
    print("4. Back to mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        broadband_menu()

    elif choice == "2":
        fiber_menu()

    elif choice == "3":
        return
    elif choice == "4":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    internet_services()


def broadband_menu():
    print("\n--- Broadband ---")
    print("1. Usage Details")
    print("2. Renew Plan")
    print("3. Change Router")
    print("4. Back")
    print("5. Back to mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Usage details shown")

    elif choice == "2":
        renew_plan()

    elif choice == "3":
        change_router()

    elif choice == "4":
        return
    elif choice == "5":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    broadband_menu()


def renew_plan():
    print("\n--- Renew Plan ---")
    print("1. Monthly")
    print("2. Quarterly")
    print("3. Yearly")
    print("4. Back")
    print("5.Back to Mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Monthly plan selected")

    elif choice == "2":
        print("Quarterly plan selected")

    elif choice == "3":
        print("Yearly plan selected")

    elif choice == "4":
        return
    
    elif choice == "5":
        ivr_menu()
        return 

    else:
        print("Invalid choice")

    renew_plan()


def change_router():
    print("\n--- Change Router ---")
    print("1. Technician Visit")
    print("2. Self Installation Guide")
    print("3. Back")
    print("4,Back to Mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Technician will visit")

    elif choice == "2":
        print("Installation guide shown")

    elif choice == "3":
        return
    elif choice == "4":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    change_router()


def fiber_menu():
    print("\n--- Fiber ---")
    print("1. New Connection")
    print("2. Status Check")
    print("3. Back")
    print("4. Back to Mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        new_connection()

    elif choice == "2":
        print("Status checked")

    elif choice == "3":
        return
    elif choice == "4":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    fiber_menu()


def new_connection():
    print("\n--- New Connection ---")
    print("1. Residential")
    print("2. Business")
    print("3. Back")
    print("4.Back to Mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Residential connection requested")

    elif choice == "2":
        print("Business connection requested")

    elif choice == "3":
        return
    elif choice == "4":
         ivr_menu()
         return
    

    else:
        print("Invalid choice")

    new_connection()


#  TV & OTT 
def tv_ott_services():
    print("\n--- TV & OTT ---")
    print("1. Channel Packs")
    print("2. Recharge")
    print("3. Complaint")
    print("4. Back")
    print("5. Back to Mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        channel_packs()

    elif choice == "2":
        tv_recharge()

    elif choice == "3":
        complaint_menu()

    elif choice == "4":
        return
    elif choice == "5":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    tv_ott_services()


def channel_packs():
    print("\n--- Channel Packs ---")
    print("1. Sports Pack")
    print("2. Movies Pack")
    print("3. All-in-One Pack")
    print("4. Back")
    print("5.Back to Mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Sports Pack selected")

    elif choice == "2":
        print("Movies Pack selected")

    elif choice == "3":
        print("All-in-One Pack selected")

    elif choice == "4":
        return
    elif choice == "5":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    channel_packs()


def tv_recharge():
    print("\n--- TV Recharge ---")
    print("1. 1 Month")
    print("2. 6 Months")
    print("3. 12 Months")
    print("4. Back")
    print("5.Back to Mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("1 Month recharge done")

    elif choice == "2":
        print("6 Months recharge done")

    elif choice == "3":
        print("12 Months recharge done")

    elif choice == "4":
        return
    elif choice == "5":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    tv_recharge()


def complaint_menu():
    print("\n--- Complaint ---")
    print("1. No Signal")
    print("2. Overcharged")
    print("3. Back")
    print("4.Back to Mainmenu")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Complaint registered: No Signal")

    elif choice == "2":
        print("Complaint registered: Overcharged")

    elif choice == "3":
        return
    elif choice == "4":
         ivr_menu()
         return

    else:
        print("Invalid choice")

    complaint_menu()


#  START 
ivr_menu()


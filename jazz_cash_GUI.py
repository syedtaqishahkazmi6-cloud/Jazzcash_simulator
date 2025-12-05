import tkinter as tk
from tkinter import messagebox, simpledialog

# ------------------ Setup ------------------
root = tk.Tk()
root.title("JazzCash GUI")
root.geometry("420x640")
root.configure(bg="#222831")

frame = tk.Frame(root, bg="#222831")
frame.pack(fill="both", expand=True)

def clear():
    for widget in frame.winfo_children():
        widget.destroy()

def title(text):
    tk.Label(frame, text="Send Instructions", font=("Segoe UI", 16, "bold"), fg="#FFD369", bg="#222831").pack(pady=(12, 4))
    tk.Label(frame, text=text, font=("Segoe UI", 14), fg="#EEEEEE", bg="#222831").pack(pady=(0, 10))

def btn(text, cmd):
    tk.Button(frame, text=text, command=cmd, width=32, bg="#ffcc00", fg="black", activebackground="#f5b400").pack(pady=5)

# ------------------ Main Menu ------------------
def main_menu():
    clear()
    title("JazzCash")
    options = [
        ("1: Send Money", si1),
        ("2: Pay Bills", si2),
        ("3: Load & Bundles", si3),
        ("4: ReadyCash", si4),
        ("5: Payments", si5),
        ("6: My Account", si6),
        ("7: Savings & Insurance", si7),
        ("8: Rs 100 JazzLoad", si8),
        ("9: Buy Now Pay Later", si9),
        ("10: Till Payments", si10),
        ("11: Self Service", si11),
    ]
    for text, cmd in options:
        btn(text, cmd)

    tk.Button(frame, text="Cancel", command=root.quit, width=15, bg="red", fg="white").pack(side="left", padx=25, pady=20)
    tk.Button(frame, text="Send", command=lambda: messagebox.showinfo("Send", "Processing..."), width=15, bg="green", fg="white").pack(side="right", padx=25, pady=20)

# ------------------ Send Money ------------------
def si1():
    clear()
    title("Send Money")
    options = [
        ("1: To Mobile Account", to_mobile_account),
        ("2: To CNIC", to_cnic),
        ("3: To Bank", to_bank),
        ("4: To Raast/IBAN", to_raast),
        ("5: My Favourites", to_favourites),
        ("6: Cancel Transaction", cancel_transaction),
        ("00: Main Menu", main_menu),
    ]
    for text, cmd in options:
        btn(text, cmd)

def to_mobile_account():
    clear()
    title("To Mobile Account")
    providers = [
        "JazzCash", "Easypaisa Bank Limited", "Upaisa", "SadaPay", "NayaPay",
        "Konnect", "FINJA", "OneZapp", "Digitt+", "YAP", "Payvay", "Hubpay"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: send_money_flow(n))
    btn("13: Cancel Transaction", cancel_transaction)
    btn("0: Back", si1)
    btn("00: Main Menu", main_menu)

def send_money_flow(provider):
    clear()
    title(provider)
    number = simpledialog.askstring("Account Number", f"Enter {provider} Account Number:")
    if not number:
        return
    if number in ["0", "00"]:
        messagebox.showinfo("Unavailable", "This Service is currently unavailable.")
        return
    amount = simpledialog.askinteger("Amount", "Enter Amount (Rs):", minvalue=1)
    if amount:
        messagebox.showinfo("Success", f"Dear Customer, Rs {amount} has been successfully sent!\nFee: Rs 1.00\nIBN No: {number}\nTID: ************..")

def to_cnic():
    clear()
    title("To CNIC")
    options = [
        ("1: Enter receiver CNIC to transfer funds", cnic_transfer),
        ("2: Cancel Transaction", cancel_transaction),
        ("0: Back", si1)
    ]
    for text, cmd in options:
        btn(text, cmd)

def cnic_transfer():
    number = simpledialog.askstring("CNIC", "Enter CNIC Number:")
    if not number:
        return
    amount = simpledialog.askinteger("Amount", "Enter Amount (Rs):", minvalue=1)
    if amount:
        messagebox.showinfo("Success", f"Dear Customer, Rs {amount} has been successfully sent!\nFee: Rs 1.00\nCNIC: {number}\nTID: ************..")

def to_bank():
    clear()
    title("To Bank")
    banks = [
        "Meezan Bank", "HBL", "UBL", "MCB", "Allied Bank", "Bank Al Habib",
        "Bank Alfalah", "SadaPay", "Faysal Bank", "JS Bank", "Bank Islami/Aik", "Askari Bank"
    ]
    for i, name in enumerate(banks, start=1):
        btn(f"{i}: {name}", lambda: messagebox.showinfo("Bank", f"{name} selected"))
    btn("99: Next", lambda: messagebox.showinfo("Next", "This Service is currently unavailable."))

def to_raast():
    clear()
    title("To Raast/IBAN")
    simpledialog.askstring("RAAST ID", "Enter RAAST ID number (11 or 24 digits):")

def to_favourites():
    clear()
    title("My Favourites")
    options = ["Pay Favorites", "Add Favorites", "Edit Favorites", "Delete Favorite"]
    for i, text in enumerate(options, start=1):
        btn(f"{i}: {text}", lambda: messagebox.showinfo("Favourites", f"{text} selected"))
    btn("0: Back", si1)
    btn("00: Main Menu", main_menu)

def cancel_transaction():
    messagebox.showinfo("Cancel", "This Service is currently unavailable.")

# ------------------ Pay Bills ------------------
def si2():
    clear()
    title("Pay Bills")
    options = [
        ("1: Electricity", electricity_menu),
        ("2: Gas", gas_menu),
        ("3: Water", water_menu),
        ("4: Telephone", telephone_menu),
        ("5: Internet", internet_menu),
        ("6: Mobile Postpaid", mobile_postpaid_menu),
        ("7: My Favourites", favourites_menu),
        ("00: Main Menu", main_menu),
    ]
    for text, cmd in options:
        btn(text, cmd)

def electricity_menu():
    clear()
    title("Electricity")
    providers = [
        "K-Electric", "IESCO", "LESCO", "GEPCO", "PESCO", "FESCO",
        "QESCO", "MEPCO", "HESCO", "SEPCO", "NizamEnergy",
        "GB-Barkiyat", "HAZECO"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Electricity", f"{n} selected"))
    btn("0: Back", si2)
    btn("00: Main Menu", main_menu)

def gas_menu():
    clear()
    title("Gas")
    options = ["SSGC", "SNGPL"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Gas", f"{n} selected"))
    btn("0: Back", si2)
    btn("00: Main Menu", main_menu)

def water_menu():
    clear()
    title("Water")
    providers = [
        "KW&SC", "LWASA", "RWASA", "Multan WASA", "BWASA", "FWASA",
        "WSSP", "WSSC (Swat)", "Hyderabad WASA", "GWASA", "PHED Haripur",
        "QWASA", "Lahore WASA Challan", "PRMSC"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Water", f"{n} selected"))
    btn("0: Back", si2)
    btn("00: Main Menu", main_menu)

def telephone_menu():
    clear()
    title("Telephone")
    options = ["PTCL LANDLINE", "Vfone Prepaid", "Vfone Postpaid"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Telephone", f"{n} selected"))
    btn("0: Back", si2)
    btn("00: Main Menu", main_menu)

def internet_menu():
    clear()
    title("Internet")
    providers = [
        "PTCL EVO Postpaid", "PTCL EVO Prepaid", "World Call", "Nayatel",
        "Wateen", "Transworld", "Optix", "RedLinkx", "SB Link"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Internet", f"{n} selected"))
    btn("0: Back", si2)
    btn("00: Main Menu", main_menu)

def mobile_postpaid_menu():
    clear()
    title("Mobile Postpaid")
    providers = ["Jazz Postpaid", "Telenor Postpaid", "Zong Postpaid", "Ufone Postpaid", "SCO Postpaid"]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Mobile Postpaid", f"{n} selected"))
    btn("0: Back", si2)
    btn("00: Main Menu", main_menu)

def favourites_menu():
    clear()
    title("Pay Bill Favourites")
    options = ["Pay Favorites", "Add Favorites", "Edit Favorites", "Delete Favorite"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Favourites", f"{n} selected"))
    btn("0: Back", si2)
    btn("00: Main Menu", main_menu)

# ------------------ Load & Bundles ------------------
def si3():
    clear()
    title("Load & Bundles")
    options = [
        ("1: Jazz Load", lambda: load_number("Jazz/Warid")),
        ("2: Telenor Load", lambda: load_number("Telenor")),
        ("3: Zong Load", lambda: load_number("Zong")),
        ("4: Ufone Load", lambda: load_number("Ufone")),
        ("5: SCO Load", lambda: load_number("SCO")),
        ("6: Jazz Bundles", jazz_bundles),
        ("7: Telenor Bundles", telenor_bundles),
        ("8: Ufone Bundles", ufone_bundles),
        ("9: Zong Bundles", zong_bundles),
        ("10: SCO Bundles", sco_bundles),
        ("11: Mobile Postpaid", mobile_postpaid_load),
        ("00: Main Menu", main_menu),
    ]
    for text, cmd in options:
        btn(text, cmd)

def load_number(provider):
    number = simpledialog.askstring("Number", f"Enter {provider} Number (11 digits):")
    if number:
        messagebox.showinfo("Success", f"Load successful for {provider} number {number}")

def jazz_bundles():
    clear()
    title("Jazz Bundles")
    options = ["Top Offers", "All in one Offers", "6 Rupee Shop & more", "Other Bundles", "MBB Bundles"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Jazz Bundle", f"{n} selected"))
    btn("0: Back", si3)
    btn("00: Main Menu", main_menu)

def telenor_bundles():
    clear()
    title("Telenor Bundles")
    options = ["Data", "Hybrid"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Telenor Bundle", f"{n} selected"))
    btn("0: Back", si3)
    btn("00: Main Menu", main_menu)

def ufone_bundles():
    clear()
    title("Ufone Bundles")
    options = ["Data", "Hybrid"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Ufone Bundle", f"{n} selected"))
    btn("0: Back", si3)
    btn("00: Main Menu", main_menu)

def zong_bundles():
    clear()
    title("Zong Bundles")
    options = ["Data", "All in one Offers"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Zong Bundle", f"{n} selected"))
    btn("0: Back", si3)
    btn("00: Main Menu", main_menu)

def sco_bundles():
    clear()
    title("SCO Bundles")
    options = ["AJ&K", "GB"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("SCO Bundle", f"{n} selected"))
    btn("0: Back", si3)
    btn("00: Main Menu", main_menu)

def mobile_postpaid_load():
    clear()
    title("Mobile Postpaid")
    providers = ["Jazz Postpaid", "Telenor Postpaid", "Zong Postpaid", "Ufone Postpaid", "SCO Postpaid"]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Postpaid", f"{n} selected"))
    btn("0: Back", si3)
    btn("00: Main Menu", main_menu)

# ------------------ ReadyCash ------------------
def si4():
    clear()
    title("ReadyCash")
    options = [
        ("1: Apply for ReadyCash", apply_readycash),
        ("2: Repay ReadyCash", repay_readycash),
        ("3: ReadyCash Repayment History", repayment_history),
        ("4: ReadyCash Terms & Conditions", readycash_terms),
        ("0: Back", main_menu),
        ("00: Main Menu", main_menu),
    ]
    for text, cmd in options:
        btn(text, cmd)

def apply_readycash():
    clear()
    title("Apply for ReadyCash")
    options = ["1500", "2000", "2500", "Enter amount up to Rs 2500"]
    for i, amt in enumerate(options, start=1):
        btn(f"{i}: {amt}", lambda a=amt: messagebox.showinfo("ReadyCash", f"You selected {a}"))
    btn("0: Back", si4)
    btn("00: Main Menu", main_menu)

def repay_readycash():
    messagebox.showinfo("ReadyCash", "Dear Customer, currently you do not have any outstanding loan to repay.\nDial *786*4*1# to get ReadyCash Loan.")

def repayment_history():
    messagebox.showinfo("ReadyCash", "You do not have any ReadyCash repayment history.")

def readycash_terms():
    messagebox.showinfo("ReadyCash", "Dear customer, a link has been sent to you via SMS.\nIf not received, please request again.")

# ------------------ Payments ------------------
def si5():
    clear()
    title("Payments")
    options = [
        ("1: Government Payments", government_payments),
        ("2: Traffic Challan", traffic_challan),
        ("3: Loan Repayment", loan_repayment),
        ("4: Rider Collection", rider_collection),
        ("5: Travel Payment", travel_payment),
        ("6: Education Payment", education_payment),
        ("7: State Life", state_life),
        ("8: Corporate Payment", corporate_payment),
        ("9: Donate", donate_menu),
        ("10: Health Payments", health_payments),
        ("99: Next", lambda: messagebox.showinfo("Payments", "This Service is currently unavailable.")),
    ]
    for text, cmd in options:
        btn(text, cmd)

def government_payments():
    clear()
    title("Government Payments")
    providers = [
        "Excise & Tax payments", "Government of Punjab", "FBR", "NADRA",
        "Punjab Food Authority", "Naya Housing Scheme", "Evacuee Trust Property Board",
        "KPITB", "CRMS"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Gov Payment", f"{n} selected"))
    btn("0: Back", si5)
    btn("00: Main Menu", main_menu)

def traffic_challan():
    clear()
    title("Traffic Challan")
    providers = ["Punjab Traffic Challan", "Islamabad Traffic Police", "Karachi Traffic Police"]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Traffic Challan", f"{n} selected"))
    btn("0: Back", si5)
    btn("00: Main Menu", main_menu)

def loan_repayment():
    clear()
    title("Loan Repayment")
    providers = [
        "KBL", "Kashf Foundation", "NRSP", "DAMEN", "SRSO", "SAFCO MICROFINANCE COMPANY",
        "OPRCT", "WASIL", "Barwaqt", "Zaroorat Cash", "OPD", "ADVANS", "NRSP Bank"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Loan Repayment", f"{n} selected"))
    btn("99: Next", lambda: messagebox.showinfo("Loan Repayment", "This Service is currently unavailable."))

def rider_collection():
    clear()
    title("Rider Collection")
    providers = ["Food Panda", "BYKEA", "Krave Mart"]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Rider Collection", f"{n} selected"))
    btn("0: Back", si5)
    btn("00: Main Menu", main_menu)

def travel_payment():
    clear()
    title("Travel Payment")
    providers = ["MTAG", "Zu Peshawar", "PIA"]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Travel Payment", f"{n} selected"))
    btn("0: Back", si5)
    btn("00: Main Menu", main_menu)

def education_payment():
    clear()
    title("Education Payment")
    providers = [
        "AIOU", "NTS", "Karachi Public School", "KuickPay",
        "The Islamia University of Bahawalpur", "Fauji Foundation Schools",
        "FBISE Islamabad", "ETEA"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Education Payment", f"{n} selected"))
    btn("99: Next", lambda: messagebox.showinfo("Education Payment", "This Service is currently unavailable."))

def state_life():
    messagebox.showinfo("State Life", "State Life Loan Repayment option selected.")

def corporate_payment():
    clear()
    title("Corporate Payment")
    providers = [
        "Oneload", "National Police Foundation", "Temar Diagnostic Centre", "DigiKhata",
        "Green Pay", "Waada", "Voucher Payments", "Mverse", "CBA", "MUSHALI"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Corporate Payment", f"{n} selected"))
    btn("0: Back", si5)
    btn("00: Main Menu", main_menu)

def donate_menu():
    clear()
    title("Donate")
    providers = [
        "Pakistan Tehreek-e-Insaf", "Balochistan Flood Relief Fund", "Shaukat Khanum",
        "Indus Foundation", "Edhi Foundation", "Chhipa", "Saylani"
    ]
    for i, name in enumerate(providers, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Donate", f"{n} selected"))
    btn("99: Next", lambda: messagebox.showinfo("Donate", "This Service is currently unavailable."))

def health_payments():
    messagebox.showinfo("Health Payments", "National Medical Center option selected.")

# ------------------ My Account ------------------
def si6():
    clear()
    title("My Account")
    options = [
        ("1: Manage MPIN", manage_mpin),
        ("2: Check Balance", check_balance),
        ("3: Mini Statement", mini_statement),
        ("4: Debit Card", debit_card_menu),
        ("5: RAAST ID Management", raast_id_menu),
        ("6: Bank Transfers", bank_transfers),
        ("7: Redeem Rewards", redeem_rewards),
        ("8: Update Email", update_email),
        ("9: Change Language", change_language),
        ("00: Main Menu", main_menu),
    ]
    for text, cmd in options:
        btn(text, cmd)

def manage_mpin():
    clear()
    title("Manage MPIN")
    options = ["Change MPIN", "Forget MPIN"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("MPIN", f"{n} selected"))
    btn("0: Back", si6)
    btn("00: Main Menu", main_menu)

def check_balance():
    messagebox.showinfo("Balance", "Enter your 4 digit MPIN. Fee: Rs. 0.58")

def mini_statement():
    clear()
    title("Mini Statement")
    options = ["SMS", "E-mail"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Mini Statement", f"{n} selected"))
    btn("0: Back", si6)
    btn("00: Main Menu", main_menu)

def debit_card_menu():
    clear()
    title("Debit Card")
    options = ["Order Card", "Track Card", "Create Card PIN", "Manage Card", "Block Card", "Unblock Card"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Debit Card", f"{n} selected"))
    btn("0: Back", si6)
    btn("00: Main Menu", main_menu)

def raast_id_menu():
    clear()
    title("RAAST ID Management")
    options = ["Create your RAAST ID", "Delete your RAAST ID"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("RAAST ID", f"{n} selected"))
    btn("0: Back", si6)
    btn("00: Main Menu", main_menu)

def bank_transfers():
    clear()
    title("Bank Transfers")
    options = ["From Mobilink Bank", "To Mobilink Bank"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Bank Transfer", f"{n} selected"))
    btn("0: Back", si6)
    btn("00: Main Menu", main_menu)

def redeem_rewards():
    messagebox.showinfo("Rewards", "Cashback Rewards option selected.")

def update_email():
    email = simpledialog.askstring("Email", "Please enter your complete email address (e.g., abc@gmail.com):")
    if email:
        messagebox.showinfo("Email Updated", f"Your email has been updated to {email}")

def change_language():
    clear()
    title("Change Language")
    options = ["English", "Urdu", "Roman Urdu"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Language", f"{n} selected"))
    btn("0: Back", si6)
    btn("00: Main Menu", main_menu)

# ------------------ Savings & Insurance ------------------
def si7():
    clear()
    title("Savings & Insurance")
    options = [
        ("1: Subscribe Savings", subscribe_savings),
        ("2: Unsubscribe Savings", unsubscribe_savings),
        ("3: Insurance", insurance_menu),
        ("00: Main Menu", main_menu),
    ]
    for text, cmd in options:
        btn(text, cmd)

def subscribe_savings():
    clear()
    title("Subscribe Savings")
    plans = [
        "Saver's Club 15", "Basic Savings", "Super Savings", "Prime Savings",
        "Ultra Savings", "Advanced Savings", "Elite Savings", "Women", "Women L1"
    ]
    for i, plan in enumerate(plans, start=1):
        btn(f"{i}: {plan}", lambda p=plan: messagebox.showinfo("Savings", f"{p} selected"))
    btn("0: Back", si7)
    btn("00: Main Menu", main_menu)

def unsubscribe_savings():
    messagebox.showinfo("Savings", "You have not subscribed to any savings plan.\nEnter 1 to subscribe to a savings plan.")

def insurance_menu():
    clear()
    title("Insurance")
    options = ["Subscribe Insurance Plan", "Unsubscribe Insurance Plan"]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Insurance", f"{n} selected"))
    btn("0: Back", si7)
    btn("00: Main Menu", main_menu)

# ------------------ Rs 100 JazzLoad ------------------
def si8():
    clear()
    title("Rs 100 JazzLoad")
    number = simpledialog.askstring("Jazz/Warid", "Enter Jazz/Warid Number (11 digits):")
    if number:
        messagebox.showinfo("Success", f"Mobile Load for Prepaid number {number}\nRs 100.00 purchased\nFee: Rs 1.00\nTID: ************..")

# ------------------ Buy Now Pay Later ------------------
def si9():
    clear()
    title("Buy Now Pay Later")
    messagebox.showinfo("BNPL", "You do not have any pending repayments for Buy Now, Pay Later.")

# ------------------ Till Payments ------------------
def si10():
    clear()
    title("Till Payments")
    till_id = simpledialog.askstring("Till ID", "Enter Till ID:")
    if not till_id:
        return
    amount = simpledialog.askinteger("Amount", "Enter Amount (Rs):", minvalue=1)
    if amount:
        messagebox.showinfo("Success", f"Dear Customer, Rs {amount} has been successfully sent!\nTID: {till_id}\nFee: Rs 1.00")

# ------------------ Self Service ------------------
def si11():
    clear()
    title("Self Service")
    options = [
        ("1: Register Complaint", register_complaint),
        ("2: Help", help_menu),
        ("3: Check Limits", check_limits),
        ("4: IBAN", show_iban),
        ("5: CNIC expiry update", lambda: messagebox.showinfo("Unavailable", "This Service is currently unavailable.")),
        ("6: Cancel Transaction", lambda: messagebox.showinfo("Unavailable", "This Service is currently unavailable.")),
        ("7: Account Closure Request", lambda: messagebox.showinfo("Unavailable", "This Service is currently unavailable.")),
        ("00: Main Menu", main_menu),
    ]
    for text, cmd in options:
        btn(text, cmd)

def register_complaint():
    clear()
    title("Register Complaint")
    options = [
        "Report Fraudulent/Scam Attempt (Call received to attempt fraud)",
        "Report Fraudulent Transaction (Money lost by sharing MPIN)"
    ]
    for i, name in enumerate(options, start=1):
        btn(f"{i}: {name}", lambda n=name: messagebox.showinfo("Complaint", f"{n} selected"))
    btn("0: Back", si11)
    btn("00: Main Menu", main_menu)

def help_menu():
    clear()
    title("Help")
   # Start the GUI
main_menu()
root.mainloop()
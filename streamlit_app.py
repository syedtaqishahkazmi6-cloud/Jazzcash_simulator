import streamlit as st

# ----- Page config & theme-like styling -----
st.set_page_config(page_title="JazzCash GUI", page_icon="💳", layout="centered")
# Sidebar branding
st.sidebar.image("logo.png", width=180)
st.sidebar.markdown("### JazzCash Simulator")
st.sidebar.markdown("Powered by Streamlit")
st.sidebar.markdown("Syed Taqi Shah Kazmi")
# Header styling helper
def header(subtitle):
    st.markdown(
        f"<h2 style='color:#FFD369; margin-bottom:0;'>Send Instructions</h2>"
        f"<p style='color:#EEEEEE; font-size:18px; margin-top:4px;'>{subtitle}</p>",
        unsafe_allow_html=True
    )

# State helpers
def set_menu(menu_name):
    st.session_state.menu = menu_name

def set_submenu(name):
    st.session_state.submenu = name

def back_to_main():
    set_menu("Main")

# Init state
if "menu" not in st.session_state:
    set_menu("Main")
if "submenu" not in st.session_state:
    st.session_state.submenu = None

# Reusable components
def menu_buttons(buttons):
    cols = st.columns(1)
    for label, callback in buttons:
        if cols[0].button(label, use_container_width=True):
            callback()

def unavailable():
    st.info("This Service is currently unavailable.")

def success_message(msg):
    st.success(msg)

# ---------- Menus implementation ----------

def main_menu():
    header("JazzCash")
    menu_buttons([
        ("1: Send Money", lambda: set_menu("Send Money")),
        ("2: Pay Bills", lambda: set_menu("Pay Bills")),
        ("3: Load & Bundles", lambda: set_menu("Load & Bundles")),
        ("4: ReadyCash", lambda: set_menu("ReadyCash")),
        ("5: Payments", lambda: set_menu("Payments")),
        ("6: My Account", lambda: set_menu("My Account")),
        ("7: Savings & Insurance", lambda: set_menu("Savings & Insurance")),
        ("8: Rs 100 JazzLoad", lambda: set_menu("Rs 100 JazzLoad")),
        ("9: Buy Now Pay Later", lambda: set_menu("Buy Now Pay Later")),
        ("10: Till Payments", lambda: set_menu("Till Payments")),
        ("11: Self Service", lambda: set_menu("Self Service")),
    ])
    cols = st.columns(2)
    if cols[0].button("Cancel", use_container_width=True):
        st.stop()
    if cols[1].button("Send", use_container_width=True):
        st.info("Processing...")

# ---- Send Money ----
def send_money_menu():
    header("Send Money")
    menu_buttons([
        ("1: To Mobile Account", lambda: set_submenu("To Mobile Account")),
        ("2: To CNIC", lambda: set_submenu("To CNIC")),
        ("3: To Bank", lambda: set_submenu("To Bank")),
        ("4: To Raast/IBAN", lambda: set_submenu("To Raast")),
        ("5: My Favourites", lambda: set_submenu("Favourites")),
        ("6: Cancel Transaction", unavailable),
        ("00: Main Menu", back_to_main),
    ])

    # Submenus
    if st.session_state.submenu == "To Mobile Account":
        header("To Mobile Account")
        providers = [
            "JazzCash", "Easypaisa Bank Limited", "Upaisa", "SadaPay", "NayaPay",
            "Konnect", "FINJA", "OneZapp", "Digitt+", "YAP", "Payvay", "Hubpay"
        ]
        choice = st.selectbox("Select provider:", providers)
        acc = st.text_input(f"Enter {choice} Account Number")
        amount = st.number_input("Enter Amount (Rs):", min_value=0, step=1)
        cols = st.columns(3)
        if cols[0].button("Confirm"):
            if acc in ("0", "00"):
                unavailable()
            elif amount > 0 and acc.strip():
                success_message(f"Dear Customer, Rs {amount} has been successfully sent!\nFee: Rs 1.00\nIBN No: {acc}\nTID: ************..")
            else:
                st.warning("Please enter a valid account and amount.")
        if cols[1].button("0: Back"):
            set_submenu(None)
        if cols[2].button("00: Main Menu"):
            set_submenu(None); back_to_main()

    elif st.session_state.submenu == "To CNIC":
        header("To CNIC")
        menu_buttons([
            ("1: Enter receiver CNIC to transfer funds", lambda: set_submenu("CNIC Transfer")),
            ("2: Cancel Transaction", unavailable),
            ("0: Back", lambda: set_submenu(None)),
        ])
        if st.session_state.submenu == "CNIC Transfer":
            cnic = st.text_input("Enter CNIC Number")
            amount = st.number_input("Enter Amount (Rs):", min_value=0, step=1)
            if st.button("Confirm"):
                if amount > 0 and cnic.strip():
                    success_message(f"Dear Customer, Rs {amount} has been successfully sent!\nFee: Rs 1.00\nCNIC: {cnic}\nTID: ************..")
                else:
                    st.warning("Please enter a valid CNIC and amount.")

    elif st.session_state.submenu == "To Bank":
        header("To Bank")
        banks = [
            "Meezan Bank", "HBL", "UBL", "MCB", "Allied Bank", "Bank Al Habib",
            "Bank Alfalah", "SadaPay", "Faysal Bank", "JS Bank", "Bank Islami/Aik", "Askari Bank"
        ]
        st.selectbox("Select bank:", banks)
        if st.button("99: Next"):
            unavailable()

    elif st.session_state.submenu == "To Raast":
        header("To Raast/IBAN")
        raast = st.text_input("Enter RAAST ID number (11 or 24 digits)")
        if st.button("Submit"):
            st.info("Captured.")

    elif st.session_state.submenu == "Favourites":
        header("My Favourites")
        action = st.selectbox("Select:", ["Pay Favorites", "Add Favorites", "Edit Favorites", "Delete Favorite"])
        if st.button("Perform"):
            st.info(f"{action} selected.")
        cols = st.columns(2)
        if cols[0].button("0: Back"):
            set_submenu(None)
        if cols[1].button("00: Main Menu"):
            set_submenu(None); back_to_main()

# ---- Pay Bills ----
def pay_bills_menu():
    header("Pay Bills")
    menu_buttons([
        ("1: Electricity", lambda: set_submenu("Electricity")),
        ("2: Gas", lambda: set_submenu("Gas")),
        ("3: Water", lambda: set_submenu("Water")),
        ("4: Telephone", lambda: set_submenu("Telephone")),
        ("5: Internet", lambda: set_submenu("Internet")),
        ("6: Mobile Postpaid", lambda: set_submenu("Mobile Postpaid")),
        ("7: My Favourites", lambda: set_submenu("Bills Favourites")),
        ("00: Main Menu", back_to_main),
    ])

    def simple_list_menu(title, items):
        header(title)
        st.selectbox("Select:", items)
        cols = st.columns(2)
        if cols[0].button("0: Back"):
            set_submenu(None)
        if cols[1].button("00: Main Menu"):
            set_submenu(None); back_to_main()

    if st.session_state.submenu == "Electricity":
        simple_list_menu("Electricity", [
            "K-Electric", "IESCO", "LESCO", "GEPCO", "PESCO", "FESCO",
            "QESCO", "MEPCO", "HESCO", "SEPCO", "NizamEnergy",
            "GB-Barkiyat", "HAZECO"
        ])
    elif st.session_state.submenu == "Gas":
        simple_list_menu("Gas", ["SSGC", "SNGPL"])
    elif st.session_state.submenu == "Water":
        simple_list_menu("Water", [
            "KW&SC", "LWASA", "RWASA", "Multan WASA", "BWASA", "FWASA",
            "WSSP", "WSSC (Swat)", "Hyderabad WASA", "GWASA", "PHED Haripur",
            "QWASA", "Lahore WASA Challan", "PRMSC"
        ])
    elif st.session_state.submenu == "Telephone":
        simple_list_menu("Telephone", ["PTCL LANDLINE", "Vfone Prepaid", "Vfone Postpaid"])
    elif st.session_state.submenu == "Internet":
        simple_list_menu("Internet", [
            "PTCL EVO Postpaid", "PTCL EVO Prepaid", "World Call", "Nayatel",
            "Wateen", "Transworld", "Optix", "RedLinkx", "SB Link"
        ])
    elif st.session_state.submenu == "Mobile Postpaid":
        simple_list_menu("Mobile Postpaid", [
            "Jazz Postpaid", "Telenor Postpaid", "Zong Postpaid", "Ufone Postpaid", "SCO Postpaid"
        ])
    elif st.session_state.submenu == "Bills Favourites":
        simple_list_menu("Pay Bill Favourites", ["Pay Favorites", "Add Favorites", "Edit Favorites", "Delete Favorite"])

# ---- Load & Bundles ----
def load_bundles_menu():
    header("Load & Bundles")
    menu_buttons([
        ("1: Jazz Load", lambda: set_submenu("Jazz Load")),
        ("2: Telenor Load", lambda: set_submenu("Telenor Load")),
        ("3: Zong Load", lambda: set_submenu("Zong Load")),
        ("4: Ufone Load", lambda: set_submenu("Ufone Load")),
        ("5: SCO Load", lambda: set_submenu("SCO Load")),
        ("6: Jazz Bundles", lambda: set_submenu("Jazz Bundles")),
        ("7: Telenor Bundles", lambda: set_submenu("Telenor Bundles")),
        ("8: Ufone Bundles", lambda: set_submenu("Ufone Bundles")),
        ("9: Zong Bundles", lambda: set_submenu("Zong Bundles")),
        ("10: SCO Bundles", lambda: set_submenu("SCO Bundles")),
        ("11: Mobile Postpaid", lambda: set_submenu("Mobile Postpaid Load")),
        ("00: Main Menu", back_to_main),
    ])

    def number_load(title):
        header(title)
        number = st.text_input(f"Enter {title.split()[0]} Number (11 digits)")
        if st.button("Confirm"):
            if number.strip():
                success_message(f"Load successful for {title.split()[0]} number {number}")
            else:
                st.warning("Please enter a valid number.")
        if st.button("0: Back"):
            set_submenu(None)

    if st.session_state.submenu in ("Jazz Load", "Telenor Load", "Zong Load", "Ufone Load", "SCO Load"):
        number_load(st.session_state.submenu)
    elif st.session_state.submenu == "Jazz Bundles":
        header("Jazz Bundles")
        bundle = st.selectbox("Select:", ["Top Offers", "All in one Offers", "6 Rupee Shop & more", "Other Bundles", "MBB Bundles"])
        if st.button("Select"):
            st.info(f"{bundle} selected")
    elif st.session_state.submenu in ("Telenor Bundles", "Ufone Bundles"):
        header(st.session_state.submenu)
        bundle = st.selectbox("Select:", ["Data", "Hybrid"])
        if st.button("Select"):
            st.info(f"{bundle} selected")
    elif st.session_state.submenu == "Zong Bundles":
        header("Zong Bundles")
        bundle = st.selectbox("Select:", ["Data", "All in one Offers"])
        if st.button("Select"):
            st.info(f"{bundle} selected")
    elif st.session_state.submenu == "SCO Bundles":
        header("SCO Bundles")
        bundle = st.selectbox("Select:", ["AJ&K", "GB"])
        if st.button("Select"):
            st.info(f"{bundle} selected")
    elif st.session_state.submenu == "Mobile Postpaid Load":
        header("Mobile Postpaid")
        st.selectbox("Select:", ["Jazz Postpaid", "Telenor Postpaid", "Zong Postpaid", "Ufone Postpaid", "SCO Postpaid"])
        if st.button("Select"):
            st.info("Selected")

# ---- ReadyCash ----
def readycash_menu():
    header("ReadyCash")
    menu_buttons([
        ("1: Apply for ReadyCash", lambda: set_submenu("Apply ReadyCash")),
        ("2: Repay ReadyCash", lambda: set_submenu("Repay ReadyCash")),
        ("3: ReadyCash Repayment History", lambda: set_submenu("ReadyCash History")),
        ("4: ReadyCash Terms & Conditions", lambda: set_submenu("ReadyCash Terms")),
        ("0: Back", back_to_main),
        ("00: Main Menu", back_to_main),
    ])
    if st.session_state.submenu == "Apply ReadyCash":
        header("Apply for ReadyCash")
        choice = st.selectbox("Select amount:", ["1500", "2000", "2500", "Enter amount up to Rs 2500"])
        if choice == "Enter amount up to Rs 2500":
            val = st.number_input("Enter amount (<= 2500):", min_value=0, max_value=2500, step=1)
            if st.button("Apply"):
                st.info(f"You selected {val}")
        else:
            if st.button("Apply"):
                st.info(f"You selected {choice}")
    elif st.session_state.submenu == "Repay ReadyCash":
        st.info("Dear Customer, currently you do not have any outstanding loan to repay.\nDial *786*4*1# to get ReadyCash Loan.")
    elif st.session_state.submenu == "ReadyCash History":
        st.info("You do not have any ReadyCash repayment history.")
    elif st.session_state.submenu == "ReadyCash Terms":
        st.info("Dear customer, a link has been sent to you via SMS.\nIf not received, please request again.")

# ---- Payments ----
def payments_menu():
    header("Payments")
    menu_buttons([
        ("1: Government Payments", lambda: set_submenu("Government Payments")),
        ("2: Traffic Challan", lambda: set_submenu("Traffic Challan")),
        ("3: Loan Repayment", lambda: set_submenu("Loan Repayment")),
        ("4: Rider Collection", lambda: set_submenu("Rider Collection")),
        ("5: Travel Payment", lambda: set_submenu("Travel Payment")),
        ("6: Education Payment", lambda: set_submenu("Education Payment")),
        ("7: State Life", lambda: set_submenu("State Life")),
        ("8: Corporate Payment", lambda: set_submenu("Corporate Payment")),
        ("9: Donate", lambda: set_submenu("Donate")),
        ("10: Health Payments", lambda: set_submenu("Health Payments")),
        ("99: Next", unavailable),
    ])
    def list_select(title, items):
        header(title)
        st.selectbox("Select:", items)
        if st.button("0: Back"):
            set_submenu(None)
        if st.button("00: Main Menu"):
            set_submenu(None); back_to_main()

    if st.session_state.submenu == "Government Payments":
        list_select("Government Payments", [
            "Excise & Tax payments", "Government of Punjab", "FBR", "NADRA",
            "Punjab Food Authority", "Naya Housing Scheme", "Evacuee Trust Property Board", "KPITB", "CRMS"
        ])
    elif st.session_state.submenu == "Traffic Challan":
        list_select("Traffic Challan", ["Punjab Traffic Challan", "Islamabad Traffic Police", "Karachi Traffic Police"])
    elif st.session_state.submenu == "Loan Repayment":
        header("Loan Repayment")
        st.selectbox("Select:", [
            "KBL", "Kashf Foundation", "NRSP", "DAMEN", "SRSO", "SAFCO MICROFINANCE COMPANY",
            "OPRCT", "WASIL", "Barwaqt", "Zaroorat Cash", "OPD", "ADVANS", "NRSP Bank"
        ])
        if st.button("99: Next"): unavailable()
    elif st.session_state.submenu == "Rider Collection":
        list_select("Rider Collection", ["Food Panda", "BYKEA", "Krave Mart"])
    elif st.session_state.submenu == "Travel Payment":
        list_select("Travel Payment", ["MTAG", "Zu Peshawar", "PIA"])
    elif st.session_state.submenu == "Education Payment":
        header("Education Payment")
        st.selectbox("Select:", [
            "AIOU", "NTS", "Karachi Public School", "KuickPay",
            "The Islamia University of Bahawalpur", "Fauji Foundation Schools",
            "FBISE Islamabad", "ETEA"
        ])
        if st.button("99: Next"): unavailable()
    elif st.session_state.submenu == "State Life":
        st.info("State Life Loan Repayment option selected.")
    elif st.session_state.submenu == "Corporate Payment":
        list_select("Corporate Payment", [
            "Oneload", "National Police Foundation", "Temar Diagnostic Centre", "DigiKhata",
            "Green Pay", "Waada", "Voucher Payments", "Mverse", "CBA", "MUSHALI"
        ])
    elif st.session_state.submenu == "Donate":
        header("Donate")
        st.selectbox("Select:", [
            "Pakistan Tehreek-e-Insaf", "Balochistan Flood Relief Fund", "Shaukat Khanum",
            "Indus Foundation", "Edhi Foundation", "Chhipa", "Saylani"
        ])
        if st.button("99: Next"): unavailable()
    elif st.session_state.submenu == "Health Payments":
        st.info("National Medical Center option selected.")

# ---- My Account ----
def my_account_menu():
    header("My Account")
    menu_buttons([
        ("1: Manage MPIN", lambda: set_submenu("Manage MPIN")),
        ("2: Check Balance", lambda: set_submenu("Check Balance")),
        ("3: Mini Statement", lambda: set_submenu("Mini Statement")),
        ("4: Debit Card", lambda: set_submenu("Debit Card")),
        ("5: RAAST ID Management", lambda: set_submenu("RAAST ID")),
        ("6: Bank Transfers", lambda: set_submenu("Bank Transfers")),
        ("7: Redeem Rewards", lambda: set_submenu("Redeem Rewards")),
        ("8: Update Email", lambda: set_submenu("Update Email")),
        ("9: Change Language", lambda: set_submenu("Change Language")),
        ("00: Main Menu", back_to_main),
    ])

    if st.session_state.submenu == "Manage MPIN":
        header("Manage MPIN")
        choice = st.selectbox("Select:", ["Change MPIN", "Forget MPIN"])
        if choice == "Change MPIN":
            current = st.text_input("Enter your current 4 digit MPIN:", type="password")
            new = st.text_input("Enter new 4 digit MPIN:", type="password")
            if st.button("Change"):
                if current and new and len(new) == 4:
                    st.success(f"Your MPIN has successfully changed to: {new}")
                else:
                    st.warning("Please enter valid MPINs.")
        else:
            cnic = st.text_input("Enter your CNIC:")
            new = st.text_input("Enter new 4 digit MPIN:", type="password")
            if st.button("Reset"):
                if cnic and new and len(new) == 4:
                    st.success(f"Your MPIN has successfully changed to: {new}")
                else:
                    st.warning("Please enter valid CNIC and MPIN.")
    elif st.session_state.submenu == "Check Balance":
        st.info("Enter your 4 digits MPIN. Fee: Rs. 0.58")
    elif st.session_state.submenu == "Mini Statement":
        header("Mini Statement")
        st.selectbox("Select:", ["SMS", "E-mail"])
        if st.button("Select"): st.info("Selected.")
    elif st.session_state.submenu == "Debit Card":
        header("Debit Card")
        st.selectbox("Select:", ["Order Card", "Track Card", "Create Card PIN", "Manage Card", "Block Card", "Unblock Card"])
        if st.button("Select"): st.info("Selected.")
    elif st.session_state.submenu == "RAAST ID":
        header("RAAST ID Management")
        st.selectbox("Select:", ["Create your RAAST ID", "Delete your RAAST ID"])
        if st.button("Select"): st.info("Selected.")
    elif st.session_state.submenu == "Bank Transfers":
        header("Bank Transfers")
        st.selectbox("Select:", ["From Mobilink Bank", "To Mobilink Bank"])
        if st.button("Select"): st.info("Selected.")
    elif st.session_state.submenu == "Redeem Rewards":
        st.info("Cashback Rewards option selected.")
    elif st.session_state.submenu == "Update Email":
        email = st.text_input("Please enter your complete email address (e.g., abc@gmail.com)")
        if st.button("Update"):
            if email and "@" in email:
                st.success(f"Your email has been updated to {email}")
            else:
                st.warning("Please enter a valid email.")
    elif st.session_state.submenu == "Change Language":
        header("Change Language")
        st.selectbox("Select:", ["English", "Urdu", "Roman Urdu"])
        if st.button("Select"): st.info("Selected.")

# ---- Savings & Insurance ----
def savings_insurance_menu():
    header("Savings & Insurance")
    menu_buttons([
        ("1: Subscribe Savings", lambda: set_submenu("Subscribe Savings")),
        ("2: Unsubscribe Savings", lambda: set_submenu("Unsubscribe Savings")),
        ("3: Insurance", lambda: set_submenu("Insurance")),
        ("00: Main Menu", back_to_main),
    ])
    if st.session_state.submenu == "Subscribe Savings":
        header("Subscribe Savings")
        st.selectbox("Select plan:", [
            "Saver's Club 15", "Basic Savings", "Super Savings", "Prime Savings",
            "Ultra Savings", "Advanced Savings", "Elite Savings", "Women", "Women L1"
        ])
        if st.button("Select"): st.info("Selected.")
    elif st.session_state.submenu == "Unsubscribe Savings":
        st.info("You have not subscribed to any savings plan.\nEnter 1 to subscribe to a savings plan.")
    elif st.session_state.submenu == "Insurance":
        header("Insurance")
        st.selectbox("Select:", ["Subscribe Insurance Plan", "Unsubscribe Insurance Plan"])
        if st.button("Select"): st.info("Selected.")

# ---- Rs 100 JazzLoad ----
def jazzload_100_menu():
    header("Rs 100 JazzLoad")
    number = st.text_input("Enter Jazz/Warid Number (11 digits)")
    if st.button("Buy"):
        if number.strip():
            success_message(f"Mobile Load for Prepaid number {number}\nRs 100.00 purchased\nFee: Rs 1.00\nTID: ************..")
        else:
            st.warning("Please enter a valid number.")

# ---- Buy Now Pay Later ----
def bnpl_menu():
    header("Buy Now Pay Later")
    st.info("You do not have any pending repayments for Buy Now, Pay Later.")

# ---- Till Payments ----
def till_payments_menu():
    header("Till Payments")
    till_id = st.text_input("Enter Till ID")
    amount = st.number_input("Enter Amount (Rs):", min_value=0, step=1)
    cols = st.columns(3)
    if cols[0].button("1: Other Raast Options"):
        unavailable()
    if cols[1].button("0: Back"):
        back_to_main()
    if cols[2].button("00: Main Menu"):
        back_to_main()
    if st.button("Send"):
        if till_id.strip() and amount > 0:
            success_message(f"Dear Customer, Rs {amount} has been successfully sent!\nTID: {till_id}\nFee: Rs 1.00")
        else:
            st.warning("Please enter a valid Till ID and amount.")

# ---- Self Service ----
def self_service_menu():
    header("Self Service")
    menu_buttons([
        ("1: Register Complaint", lambda: set_submenu("Register Complaint")),
        ("2: Help", lambda: set_submenu("Help")),
        ("3: Check Limits", lambda: set_submenu("Check Limits")),
        ("4: IBAN", lambda: set_submenu("IBAN")),
        ("5: CNIC expiry update", unavailable),
        ("6: Cancel Transaction", unavailable),
        ("7: Account Closure Request", unavailable),
        ("00: Main Menu", back_to_main),
    ])
    if st.session_state.submenu == "Register Complaint":
        header("Register Complaint")
        st.selectbox("Select:", [
            "Report Fraudulent/Scam Attempt (Call received to attempt fraud)",
            "Report Fraudulent Transaction (Money lost by sharing MPIN)"
        ])
        if st.button("Submit"): st.info("Complaint captured.")
    elif st.session_state.submenu == "Help":
        header("Help")
        st.selectbox("Select:", [
            "Nearby Agent", "Nearby Merchant", "How to Add Balance", "Forget MPIN",
            "Increase Amount Limit", "Get Mobile Application", "Schedule Of Charges", "Terms & Conditions"
        ])
        if st.button("Open"): st.info("Selected.")
    elif st.session_state.submenu == "Check Limits":
        st.info("Enter your 4 digit MPIN")
    elif st.session_state.submenu == "IBAN":
        st.info("PK46JCMA******************\n\nOK")

# ---------- Router ----------
menu = st.session_state.menu
if menu == "Main":
    main_menu()
elif menu == "Send Money":
    send_money_menu()
elif menu == "Pay Bills":
    pay_bills_menu()
elif menu == "Load & Bundles":
    load_bundles_menu()
elif menu == "ReadyCash":
    readycash_menu()
elif menu == "Payments":
    payments_menu()
elif menu == "My Account":
    my_account_menu()
elif menu == "Savings & Insurance":
    savings_insurance_menu()
elif menu == "Rs 100 JazzLoad":
    jazzload_100_menu()
elif menu == "Buy Now Pay Later":
    bnpl_menu()
elif menu == "Till Payments":
    till_payments_menu()
elif menu == "Self Service":
    self_service_menu()
# First of all just print some data 
print("         Send Instructions        ")
print("JazzCash")
print("1:Send Money")
print("2:Pay Bills")
print("3:Load & Bundles")
print("4:ReadyCash")
print("5:Payments")
print("6:My Account")
print("7:Savings & Insurance")
print("8:Rs 100 JazzLoad")
print("9:Buy Now Pay Later")
print("10:Till Payments")
print("11:Self Service")
# get an input from user regarding to that data
choice = int(input(""))
match choice:   # functions for Send Instructions
    case 1:     # Send Money
        def si1(): # First of all just print some data 
         print("         Send Instructions        ")
         print("Send Money")
         print("1:To Mobile Account")
         print("2:To CNIC")
         print("3:To Bank")
         print("4:To Raast/IBAN")
         print("5:My Favourites")
         print("6:Cancel Transaction")
         print("00:Main Menu")
         # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                  print("         Send Instructions        ")
                  print("1:JazzCash")
                  print("2:Easypaisa Bank Limited")
                  print("3:Upaisa")
                  print("4:SadaPay")
                  print("5:NayaPay")
                  print("6:Konnect")
                  print("7:FINJA")
                  print("8:OneZapp")
                  print("9:Digitt+")
                  print("10:YAP")
                  print("11:Payvay")
                  print("12:Hubpay")
                  print("13:Cancel Transaction")
                  print("0:Back")
                  print("00:Main Menu")
                  # get an input from user regarding to that data
                  sub_choice = int(input(""))
                  match sub_choice: 
                     case 1:
                            print("         Send Instructions        ")
                            print("Enter Receiver JazzCash Account Number")
                            print("11 digits:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 2:
                            print("         Send Instructions        ")
                            print("Enter Receiver EasyPaisa Account Number")
                            print("(8 digits , 11 digits or 24 digits):")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 3:
                            print("         Send Instructions        ")
                            print("Enter Receiver Upaisa Account Number")
                            print("11 digits:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 4:
                            print("         Send Instructions        ")
                            print("Enter Receiver 11 or 16 digit Account Number:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 5:
                            print("         Send Instructions        ")
                            print("Enter Receiver 11 or 16 digit Account Number:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 6:
                            print("         Send Instructions        ")
                            print("Enter Receiver Konnet Account Number")
                            print("11 digits:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 7:
                            print("         Send Instructions        ")
                            print("Enter Receiver 11 or 16 digit Account Number:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 8:
                            print("OneZapp not found")
                            print("                 ")
                            print("       OK        ")
                     case 9:
                            print("         Send Instructions        ")
                            print("Enter Receiver 11 to 24 digitt+ :")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 10:
                            print("         Send Instructions        ")
                            print("Enter Receiver 11 or 16 digit YAP Account Number:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 11:
                            print("         Send Instructions        ")
                            print("Enter Account Number:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 12:
                            print("         Send Instructions        ")
                            print("Enter Receiver 11 or 24 digit Hubpay Account Number:")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      money = int(input("Enter Ammount:"))
                                      print("Dear Customer an Ammoount of Rs: ", money )
                                      print("has been successfully sent!")
                                      print("Fee:Rs 1.00 , IBN No:", number)
                                      print("TID:")
                                      print("************..") 
                     case 13:
                            print("         Send Instructions        ")
                            print("No transactions available for cancellation")
                            print("0:Back")
                            print("00:Main Menu")
                             # get an input from user regarding to that data
                            number = int(input(""))
                            match sub_choice: 
                                 case 0:
                                      print("This Service is currently unavailable.")
                                 case 00:
                                      print("This Service is currently unavailable.")
                                 case _:
                                      print("Invalid Input")
                     case 0:
                            print("This Service is currently unavailable.")
                     case 00:
                            print("This Service is currently unavailable.")
            case 2:
                  print("         Send Instructions        ")
                  print("1:Enter receiver CNIC to transfer funds")
                  print("2:Cancel Transactin")
                  print("0:Back")
                  sub_choice = int(input(""))
                  match sub_choice: 
                     case 1:
                            number = int(input("Enter CNIC Number:"))
                            money = int(input("Enter Ammount:"))
                            print("Dear Customer an Ammoount of Rs: ", money )
                            print("has been successfully sent!")
                            print("Fee:Rs 1.00 , CNIC:", number)
                            print("TID:")
                            print("************..") 
                     case 2:
                            print(" Transaction Cancelled Successfully!")
                     case 0:
                            print("This Service is currently unavailable.")
                     case _:
                            print(" Invalid Input ")                
            case 3:
                  print("         Send Instructions        ")
                  print("1:Meezan Bank")
                  print("2:HBL")
                  print("3:UBL")
                  print("4:MCB")
                  print("5:Allied Bank")
                  print("6:Bank Al Habib")
                  print("7:Bank Alfalah")
                  print("8:SadaPay")
                  print("9:Faysal Bank")
                  print("10:JS Bank")
                  print("11:Bank Islami/Aik")
                  print("12:Askari Bank")
                  print("99:Next")
            case 4:
                  print("         Send Instructions        ")
                  print("Enter Receiver RAAST ID number (11 or 24 digits)")
                  print("0:Back")
                  print("00:Main Menu")
            case 5:
                  print("         Send Instructions        ")
                  print("1:Pay Favorites")
                  print("2:Add Favorites")
                  print("3:Edit Favorites")
                  print("4:Delete Favorite")
                  print("0:Back")
                  print("00:Main Menu")
            case 6:
                  print("         Send Instructions        ")
                  print("1:Cancel Mobile Account transaction")
                  print("2:Cancel CNIC transaction")
                  print("3:Cancel Bank transaction")
                  print("0:Back")
                  print("00:Main Menu")
            case 00:
                   print("This Service is currently unavailable.")
            case _:
                   print("Invalid choice") 
            
        si1()
    case 2: # First of all just print some data 
        def si2(): # Pay Bills
         print("         Send Instructions        ")
         print("Pay Bills")
         print("1:Electricity")
         print("2:Gas")
         print("3:Water")
         print("4:Telephone")
         print("5:Internet")
         print("6:Mobile Postpaid")
         print("7:My Favourites")
         print("00:Main Menu")
         # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                  print("         Send Instructions        ")
                  print("1:K-Electric")
                  print("2:IESCO")
                  print("3:LESCO")
                  print("4:GEPCO")
                  print("5:PESCO")
                  print("6:FESCO")
                  print("7:QESCO")
                  print("8:MEPCO")
                  print("9:HESCO")
                  print("10:SEPCO")
                  print("11:NizamEnergy")
                  print("12:GB-Barkiyat")
                  print("13:HAZECO")
                  print("0:Back")
                  print("00:Main Menu")
            case 2:
                  print("         Send Instructions        ")
                  print("1:SSGC")
                  print("2:SNGPL")
                  print("0:Back")
                  print("00:Main Menu")
            case 3:
                  print("         Send Instructions        ")
                  print("1:KW&SC")
                  print("2:LWASA")
                  print("3:RWASA")
                  print("4:Multan WASA")
                  print("5:BWASA")
                  print("6:FWASA")
                  print("7:WSSP")
                  print("8:WSSC(Swat)")
                  print("9:Hyderabad WASA")
                  print("10:GWASA")
                  print("11:PHED Haripur")
                  print("12:QWASA")
                  print("13:Lahore WASA Challan")
                  print("14:PRMSC")
                  print("99:Next")
            case 4: 
                  print("         Send Instructions        ")
                  print("1:PTCL LANDLINE")
                  print("2:Vfone Prepaid")
                  print("3:Vfone Postpaid")
                  print("0:Back")
                  print("00:Main Menu")
            case 5:
                  print("         Send Instructions        ")
                  print("1:PTCL EVO Postpaid")
                  print("2:PTCL EVO Prepaid")
                  print("3:World Call")
                  print("4:Nayatel")
                  print("5:Wateen")
                  print("6:Transworld")
                  print("7:Optix")
                  print("8:RedLinkx")
                  print("9:SB Link")
                  print("0:Back")
                  print("00:Main Menu")
            case 6:
                  print("         Send Instructions        ")
                  print("1:Jazz Postpaid")
                  print("2:Telenor Postpaid")
                  print("3:Zong Postpaid")
                  print("4:Ufone Postpaid")
                  print("5:SCO Postpaid")
                  print("0:Back")
                  print("00:Main Menu")
            case 7:
                  print("         Send Instructions        ")
                  print("1:Pay Favorites")
                  print("2:Add Favorites")
                  print("3:Edit Favorites")
                  print("4:Delete Favorite")
                  print("0:Back")
                  print("00:Main Menu")
            case 00:
                   print("This Service is currently unavailable.")
            case _:
                   print("Invalid choice") 
            
        si2()
    case 3: # First of all just print some data 
        def si3(): # Load & Bundles
         print("         Send Instructions        ")
         print("Load & Bundles")
         print("1:Jazz Load")
         print("2:Telenor Load")
         print("3:Zong Load")
         print("4:Ufone Load")
         print("5:SCO Load")
         print("6:Jazz Bundles")
         print("7:Telenor Bundles")
         print("8:Ufone Bundles")
         print("9:Zong Bundles")
         print("10:SCO Bundles")
         print("11:Mobile Postpaid")
         print("00:Main Menu")
         # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                  print("         Send Instructions        ")
                  print("Enter Jazz/Warid Number (11 digits):")
                  print("0:Back")
                  print("00:Main Menu")
            case 2:
                  print("         Send Instructions        ")
                  print("Enter Telenor Number (11 digits):")
                  print("0:Back")
                  print("00:Main Menu")
            case 3:
                  print("         Send Instructions        ")
                  print("Enter Zong Number (11 digits):")
                  print("0:Back")
                  print("00:Main Menu")
            case 4:
                  print("         Send Instructions        ")
                  print("Enter Ufone Number (11 digits):")
                  print("0:Back")
                  print("00:Main Menu")
            case 5:
                  print("         Send Instructions        ")
                  print("Enter SCO Number (11 digits):")
                  print("0:Back")
                  print("00:Main Menu")
            case 6:
                  print("         Send Instructions        ")
                  print("1:Top Offers")
                  print("2:All in one Offers")
                  print("3:6 Rupee Shop & more")
                  print("4:Other Bundles")
                  print("5:MBB Bundles")
                  print("0:Back")
                  print("00:Main Menu")
            case 7:
                  print("         Send Instructions        ")
                  print("1:Data")
                  print("2:Hybrid")
                  print("0:Back")
                  print("00:Main Menu")
            case 8:
                  print("         Send Instructions        ")
                  print("1:Data")
                  print("2:Hybrid")
                  print("0:Back")
                  print("00:Main Menu")
            case 9:
                  print("         Send Instructions        ")
                  print("1:Data")
                  print("2:All in one Offers")
                  print("0:Back")
                  print("00:Main Menu")
            case 10:
                  print("         Send Instructions        ")
                  print("1:AJ&K")
                  print("2:GB")
                  print("0:Back")
                  print("00:Main Menu")
            case 11:
                  print("         Send Instructions        ")
                  print("1:Jazz Postpaid")
                  print("2:Telenor Postpaid")
                  print("3:Zong Postpaid")
                  print("4:Ufone Postpaid")
                  print("5:SCO Postpaid")
                  print("0:Back")
                  print("00:Main Menu")
            case 00:
                   print("This Service is currently unavailable.")
            case _:
                   print("Invalid choice") 
            
        si3()
    case 4: # First of all just print some data 
        def si4(): # ReadyCash
         print("         Send Instructions        ")
         print("ReadyCash")
         print("1:Apply for ReadyCash")
         print("2:Repay ReadyCash")
         print("3:ReadyCash Repayment History")
         print("4:ReadyCash Terms & Conditions")
         print("0:Back")
         print("00:Main Menu")
         # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                  print("         Send Instructions        ")
                  print("You are Eligible for ReadyCash ammount upto Rs 2500")
                  print("Select Option:")
                  print(" ")
                  print("1:1500")
                  print("2:2000")
                  print("3:2500")
                  print("4:Enter ammount up to Rs 2500")
                  print("0:Back")
                  print("00:Main Menu")
            case 2:
                  print("Dear Customer, currently you do ")
                  print(" not have any outstanding laon  ")
                  print(" to repay. Dial *786*4*1# to get")
                  print("      ReadyCash Loan            ")
                  print("                                ")
                  print("               OK               ")
            case 3:
                  print("         Send Instructions        ")
                  print("You do not have any Ready Cash repayment")
                  print("history.")
                  print("0:Back")
                  print("00:Main Menu")
            case 4:
                  print("Dear customer, a link has been sent")
                  print("  to you via SMS. If not received, ")
                  print("       please request again.       ")
                  print("                                   ")
                  print("               OK                  ")
            case 0:
                   print("This Service is currently unavailable.")
            case 00:
                   print("This Service is currently unavailable.")
            case _:
                   print("Invalid choice") 
            
        si4()
    case 5:  # First of all just print some data 
        def si5(): # Payments
         print("         Send Instructions        ")
         print("Payments")
         print("1:Government Payments")
         print("2:Traffic Challan")
         print("3:Loan Repayment")
         print("4:Rider Collection")
         print("5:Travel Payment")
         print("6:Education Payment")
         print("7:State Life")
         print("8:Corporate Payment")
         print("9:Donate")
         print("10:Health Payments")
         print("99:Next")
         # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                  print("         Send Instructions        ")
                  print("1:Excise & Tax payments")
                  print("2:Government of Punjab")
                  print("3:FBR")
                  print("4:NADRA")
                  print("5:Punjab Food Authority")
                  print("6:Naya Housing Scheme")
                  print("7:Evacuee Trust Property Board")
                  print("8:KPITB")
                  print("9:CRMS")
                  print("0:Back")
                  print("00:Main Menu")
            case 2:
                  print("         Send Instructions        ")
                  print("1:Punjab Traffic Challan")
                  print("2:Islamabad Traffic Police")
                  print("3:Karachi Traffic Police")
                  print("0:Back")
                  print("00:Main Menu")
            case 3:
                  print("         Send Instructions        ")
                  print("1:KBL")
                  print("2:Kashf Foundation")
                  print("3:NRSP")
                  print("4:DAMEN")
                  print("5:SRSO")
                  print("6:SAFCO MICROFINANCE COMPANY")
                  print("7:OPRCT")
                  print("8:WASIL")
                  print("9:Barwaqt")
                  print("10:Zaroorat Cash")
                  print("11:OPD")
                  print("12:ADVANS")
                  print("13:NRSP Bank")
                  print("99:Next")
            case 4:
                  print("         Send Instructions        ")
                  print("1:Fodd Panda")
                  print("2:BYKEA")
                  print("3:Krave Mart")
                  print("0:Back")
                  print("00:Main Menu")
            case 5:
                  print("         Send Instructions        ")
                  print("1:MTAG")
                  print("2:Zu Peshawar")
                  print("3:PIA")
                  print("0:Back")
                  print("00:Main Menu")
            case 6:
                  print("         Send Instructions        ")
                  print("1:AIOU")
                  print("2:NTS")
                  print("3:Karachi Public School")
                  print("4:KuickPay")
                  print("5:The Islamia University of Bahawalpur")
                  print("6:Fauji Foundation Schools")
                  print("7:FBISE ISALAMABAD")
                  print("8:ETEA")
                  print("99:Next")
            case 7:
                  print("         Send Instructions        ")
                  print("1:State Life Loan Repayment")
                  print("0:Back")
                  print("00:Main Menu")
            case 8:
                  print("         Send Instructions        ")
                  print("1:Oneload")
                  print("2:National Police Foundation")
                  print("3:Temar Diagnostic Centre")
                  print("4:DigiKhata")
                  print("5:Green Pay")
                  print("6:Waada")
                  print("7:Voucher Payments")
                  print("8:Mverse")
                  print("9:CBA")
                  print("10:MUSHALI")
                  print("0:Back")
                  print("00:Main Menu")
            case 9:
                  print("         Send Instructions        ")
                  print("1:Pakistan Tehreek-e-Insaf")
                  print("2:Balochistan's Flood Relief &")
                  print("Rehabilitation Fund")
                  print("3:Shaukat Khanum")
                  print("4:Indus Foundation")
                  print("5:Edhi Foundation")
                  print("6:Chhipa")
                  print("7:Saylani")
                  print("99:Next")
            case 10:
                  print("         Send Instructions        ")
                  print("1:National Medical Center")
                  print("0:Back")
                  print("00:Main Menu")
            case 99:
                   print("This Service is currently unavailable.")
            case _:
                   print("Invalid choice") 
            
           
        si5()
    case 6:  # First of all just print some data 
        def si6(): # My Account
         print("         Send Instructions        ")
         print("My Account")
         print("1:Manage MPIN")
         print("2:Check Balance")
         print("3:Mini Statement")
         print("4:Debit Card")
         print("5:RAAST ID Management")
         print("6:Bank Transfers")
         print("7:Redeem Rewards")
         print("8:Update Email")
         print("9:Change Language")
         print("00:Main Menu")
         # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                  print("         Send Instructions        ")
                  print("1:Change MPIN")
                  print("2:Forget MPIN")
                  print("0:Back")
                  print("00:Main Menu")
                  class MPINManager:
                       def __init__(self):
                            self.default_MPIN = 0000
                            self.CNIC = 123456789
                            self.current_MPIN = self.default_MPIN
                       def change_MPIN(self):
                           sub_choice = int(input(""))
                           match sub_choice: 
                                case 1:
                                    entered = int(input("Enter your current 4 digit MPIN: "))
                                    if entered == self.current_MPIN:
                                        new = int(input("Enter new 4 digit MPIN: "))
                                        self.current_MPIN = new
                                        print("Your MPIN has successfully changed to:", self.current_MPIN)
                                    else:
                                        print("Incorrect MPIN entered!")
                                case 2:
                                   entered = int(input("Enter your CNIC : "))
                                   if entered == self.CNIC:
                                        new = int(input("Enter new 4 digit MPIN: "))
                                        self.current_MPIN = new
                                        print("Your MPIN has successfully changed to:", self.current_MPIN)
                                   else:
                                        print("Incorrect CNIC entered!")
                                case 0:
                                     print("This Service is currently unavailable.")
                                case 00:
                                     print("This Service is currently unavailable.")                                    
                                case _:
                                     print("Invalid Input")                
                  manager = MPINManager()
                  manager.change_MPIN()

 
            case 2:
                  print("         Send Instructions        ")
                  print("Enter your 4 digits MPIN. Fee:Rs.058")
                  print("0:Back")
                  print("00:Main Menu")
            case 3:
                  print("         Send Instructions        ")
                  print("1:SMS")
                  print("2:E-mail")
                  print("0:Back")
                  print("00:Main Menu")
            case 4:
                  print("         Send Instructions        ")
                  print("1:Order Card")
                  print("2:Track Card")
                  print("3:Create Card PIN")
                  print("4:Manage Card")
                  print("5:Block Card")
                  print("6:Unblock Card")
                  print("0:Back")
                  print("00:Main Menu")
            case 5:
                  print("         Send Instructions        ")
                  print("1:Create your RAAST ID")
                  print("2:Delete your RAAST ID")
                  print("0:Back")
                  print("00:Main Menu")
            case 6:
                  print("         Send Instructions        ")
                  print("1:From Mobilink Bank")
                  print("2:To Mobilink Bank")
                  print("0:Back")
                  print("00:Main Menu")
            case 7:
                  print("         Send Instructions        ")
                  print("1:Cashback Rewards")
                  print("0:Back")
                  print("00:Main Menu")
            case 8:
                  print("         Send Instructions        ")
                  print("Please enter your complete email address")
                  print("abc@gmail.com:")
                  print("0:Back")
                  print("00:Main Menu")
            case 9:
                  print("         Send Instructions        ")
                  print("1:English")
                  print("2:Urdu")
                  print("3:Roman Urdu")
                  print("0:Back")
                  print("00:Main Menu")
            case 00:
                   print("This Service is currently unavailable.")
            case _:
                   print("Invalid choice") 
            
        si6()
    case 7: # First of all just print some data 
        def si7(): # Saving & Insurance
         print("         Send Instructions        ")
         print("1:Subscribe Savings")
         print("2:Unsubscribe Savings")
         print("3:Insurance")
         print("00:Main Menu")
          # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                  print("         Send Instructions        ")
                  print("1:Saver's Club 15")
                  print("2:Basic Savings")
                  print("3:Super Savings")
                  print("4:Prime Savings")
                  print("5:Ultra Savings")
                  print("6:Advanced Savings")
                  print("7:Elite Savings")
                  print("8:Women")
                  print("9:Women L1")
                  print("0:Back")
                  print("00:Main Menu")
            case 2:
                  print("         Send Instructions        ")
                  print("You have not subscribed to any savigs")
                  print("plan. Enter 1 to subscribe to a savings plan.")
                  print("1:Subscribe Savings")
                  print("0:Back")
                  print("00:Main Menu")
            case 3:
                  print("         Send Instructions        ")
                  print("1:Subscribe Insurance Plan")
                  print("2:Unsubscribe Insurance Plan")
                  print("0:Back")
                  print("00:Main Menu")
            case 00:
                   print("This Service is currently unavailable.")
            case _:
                   print("Invalid choice") 
            
        si7()
    case 8: # First of all just print some data 
        def si8(): #Rs 100 JazzLoad
         print("         Send Instructions        ")
         print("Enter Jazz/Warid Number (11 digits)")
         print("00:Main Menu")
          # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case _:
                   print("Mobile Load for Prepaid number ", sub_choice )
                   print("of Rs 100.00 has been purchased")
                   print("Fee:Rs 1.00 , TID:")
                   print("************..")
        si8()
    case 9: # First of all just print some data 
        def si9(): #Buy Now Pay Later
         print("         Send Instructions        ")
         print("You do not have any pending repayments for Buy Now, Pay Later.")
         print("00:Main Menu")
        si9()
    case 10:  # First of all just print some data 
        def si10():  #Till Payments
         print("         Send Instructions        ")
         print("Enter Till ID")
         print("0:Back")
         print("00:Main Menu")
         print("1:Other Raast Options")
          # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                   print("         Flash Message     ")
                   print("                           ")
                   print("Service is currently unavailable")
                   print("                           ")
                   print("            OK             ")
            case 0:
                   print("This Service is currently unavailable.")
            case 00:
                   print("This Service is currently unavailable.")
            case _:
                   print("Enter Ammount:")
                   ammout = int(input(""))
                   print("Dear Customer an ammount of",ammout )
                   print("has been successfully sent to")
                   print("TID:",sub_choice)
                   print("Fee:Rs 1.00 ")
           
        si10()
    case 11:  # First of all just print some data 
        def si11(): # Self Service
         print("         Send Instructions        ")
         print("For Customer Support Dial 4444")
         print("1:Register Complaint")
         print("2:Help")
         print("3:Check Limits")
         print("4:IBAN")
         print("5:CNIC expiry update")
         print("6:Cancel Transaction")
         print("7:Account Closure Request")
         print("00:Main Menu")
          # get an input from user regarding to that data
         sub_choice = int(input(""))
         match sub_choice: 
            case 1:
                  print("         Send Instructions        ")
                  print("Select Complaint Type:")
                  print("1:Roport Fraudulent/Scam Attemp (Call")
                  print("received to attempt fraud")
                  print("2:Report Frudulent Transaction (Money")
                  print("lost by sharing MPIN")
                  print("0:Back")
                  print("00:Main Menu")
            case 2:
                  print("         Send Instructions        ")
                  print("1:Nearby Agent")
                  print("2:Nearby Merchant")
                  print("3:How to Add Balance")
                  print("4:Forget MPIN")
                  print("5:Increase Ammount Limit")
                  print("6:Get Mobile Application")
                  print("7:Schedule Of Charges")
                  print("8:Terms & Conditions")
                  print("0:Back")
                  print("00:Main Menu")
            case 3:
                  print("         Send Instructions        ")
                  print("Enter your 4 digits MPIN")
                  print("0:Back")
                  print("00:Main Menu")
            case 4:
                  print("PK46JCMA******************")
                  print("                          ")
                  print("           OK             ")
            case 5:
                   print("This Service is currently unavailable.")
            case 6:
                   print("This Service is currently unavailable.")
            case 7:
                   print("This Service is currently unavailable.")
            case 00:
                   print("This Service is currently unavailable.") 
            case _:
                   print("Invalid choice") 
        si11()
    case _:
        print("Invalid choice")

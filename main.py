from ntpath import exists
from os import path
import json , random , string 
from pathlib import Path
from tokenize import blank_re

class Bank:
    database  = 'data.json' # Original Database
    data = []   # Dmmmy Database
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such File exists")   # Loading Data from OG to Dummy
    except Exception as err:
        print(f"An Exception Occurred as {err}")

    @classmethod
    def update(cls):
        with open(cls.database , 'w') as fs:
            fs.write(json.dumps(Bank.data))

    
    @classmethod
    def __accountgenerate(cls):
        existing = {acc["accountNo"] for acc in cls.data}
        while True:
            alpha = "IND"
            num = "000" + "".join(random.choices(string.digits, k=6))
            account_no = alpha + num
            if account_no not in existing:
                return account_no

    def Deleteaccount(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin: "))

        userdata = next(
            (
                i for i in Bank.data
                if str(i['accountNo']) == str(accnumber)
                and str(i['pin']) == str(pin)
            ),
            None
        )

        if userdata is None:
            print("Account doesn't Exist.")
            return

        confirm = input("Are you sure you want to delete your account? (yes/no): ")

        if confirm.lower() == "yes":
            Bank.data.remove(userdata)  # removes the exact object from Bank.data
            Bank.update()               # saves updated list to data.json
            print("Your Account has been Terminated Successfully.")
        else:
            print("Account Termination Cancelled.")



    def Updatedetails(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin: "))
        userdata = next(
            (
                i for i in Bank.data
                if str(i['accountNo']) == str(accnumber)
                and str(i['pin']) == str(pin)
            ),
            None
        )

        if userdata is None:
            print("Account doesn't Exist.")
            return
        
        while True:
            print("\n===== UPDATE DETAILS =====")
            print("1. Update Name")
            print("2. Update Email")
            print("3. Update Phone Number")
            print("4. Update PIN")
            print("5. Exit")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                userdata['name'] = input("Enter New Name: ")
                Bank.update()
                print("Name Updated Successfully.")

            elif choice == "2":
                userdata['email'] = input("Enter New Email: ")
                Bank.update()
                print("Email Updated Successfully.")

            elif choice == "3":
                userdata['number'] = input("Enter New Phone Number: ")
                Bank.update()
                print("Phone Number Updated Successfully.")

            elif choice == "4":
                currentpin = int(input("Enter your Current PIN to Verify: "))

                if currentpin == userdata['pin']:
                    new_pin = int(input("Enter New 4 Digit PIN: "))
                    if len(str(new_pin)) == 4:
                        userdata['pin'] = int(new_pin)
                        Bank.update()
                        print("PIN Updated Successfully.")
                    else:
                        print("PIN must contain exactly 4 digits.")
                else :
                    print("You Entered Wrong PIN. Try again.")
                    
            elif choice == "5":    # need to solve the update to Bank.data from userdata
                Bank.update() 
                print("Details Updated Successfully.")
                break
            else:
                print("Invalid Choice. Please Try Again.")
            



    def Showdetails(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin: "))
        user = []
        userdata = next(
            (
                i for i in Bank.data
                if str(i['accountNo']) == str(accnumber)
                and str(i['pin']) == str(pin)
            ),
            None
        )

        if userdata is None:
            print("Account doesn't Exist.")
        else:   
            user.append(userdata)

            print("\n----- ACCOUNT DETAILS -----")
            print(f"Name       : {user[0]['name']}")
            print(f"Age        : {user[0]['age']}")
            print(f"Email      : {user[0]['email']}")
            print(f"Phone      : {user[0]['number']}")
            print(f"Account No : {user[0]['accountNo']}")
            print(f"Balance    : ₹{user[0]['balance']}")
            
            userdata.clear()

    def Withdrawmoney(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin: "))

        userdata = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("Sorry No data Found")
        else:
            try:
                amount = float(input("Enter the Amount to Deposit: "))
                
                if amount < 0 :
                    print("The Amount entered is invalid. Please Try again.")
                elif amount > Bank.data[0]['balance'] :
                    print("Insufficient Balance in your Account. Please Try again.")
                else:
                    Bank.data[0]["balance"] -= amount
                    Bank.update()
                    print("Amount Withdraw was Successfull.")
                    print(f"Current Balance: {Bank.data[0]['balance']}")
            except Exception as err:
                print("Please enter a valid number")



    def Depositmoney(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin: "))

        userdata = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("Account doesn't Exist.")
        else:
            try:
                amount = float(input("Enter the Amount to Deposit: "))
                
                if amount < 0 or amount > 100000 :
                    print("Sorry the Amount is too much. You can Deposit between 0 - 10000")
                else:
                    print(userdata)
                    Bank.data[0]["balance"] += amount
                    Bank.update()
                    print("Amount Deposited Successfully.")
                    print(f"Current Balance: {Bank.data[0]['balance']}")
            except Exception as err:
                print("Please enter a valid number")


    def Createaccount(self):    # Function for Creating account
        info = {
            "\n""name" : input("Enter Your name: "),
            "\n""age" : int(input("Enter your Age: ")),
            "\n""email" : input("Enter your Email ID: "),
           "\n""number" : input("Enter your Phone Number: "),
            "\n""pin" : int(input("Tell your 4 Number Pin: ")),
            "\n""accountNo" : Bank.__accountgenerate(),
            "\n""balance" : 0
        }

        if info ['age'] < 18 :
            print("Sorry your age is below 18 you can't Create Your Account")
        elif len(str(info['pin'])) != 4 :
            print("Your Pin Number is not 4 digit. Please Recheck and Try Again")
        else:
            print("Your Account has been created sucessfully.")
            
            for i in info :
                print(f"{i} : {info[i]}")
                print("Please Note down Your Account Number")

            Bank.data.append(info)
            Bank.update()


user = Bank()

print("Press 1 for Creating an Account")
print("Press 2 for Depositing Money in Your Account")
print("Press 3 for Withdrawing Money from your Account")
print("Press 4 for Viewing your Account Details")
print("Press 5 for Updating your details of your Account")
print("Press 6 for terminating your Account")

check = int(input("Tell your Response:"))

if check  == 1 :
    user.Createaccount()

elif check == 2 :
    user.Depositmoney()

elif check == 3 :
    user.Withdrawmoney()

elif check == 4 :
    user.Showdetails()

elif check == 5 :
    user.Updatedetails()

elif check == 6:
    user.Deleteaccount()
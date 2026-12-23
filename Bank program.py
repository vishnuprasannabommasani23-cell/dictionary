from datetime import datetime

class Bank:
    def __init__(self,bank_name):
        self.bank_name = bank_name
        self.accounts = {}
        self.transactions = []
# create a new customer account
def create_account(seif,acc_no,name,balance=0):
    if acc_no in self.accounts:
        print("Account already exists!")
        return

    if balance < 0:
        print("Initial balance cannot be negative!")
        return

    seif.accounts[acc_no] = {
        "name": name,
        "balance": balance

    }

    print("Account created successfully")
    self.add_transaction{
        acc_no,"Account created",balance
    }


#display account details
    def display_account(self,acc_no):
        if acc_no not in self.accounts:
            print("Account not found!")
            return


        account = self.accounts[acc_no]

        print("\nAccount Details")
        print("-----------------------")
        print("Bank Name:",self.bank_name)
        print("Account Number:", acc_no)
        print("Customer Name:", account["name"])
        print("Balace Rs.",account["balance"])
    def check_balance(self,acc_no):
        if acc_no not in self.accounts:
            print("Account not found!)
            return
        print("Available balance: Rs.",self.account [acc_no]["balance"])
    bank = bank("ABC National Bank")

    while True:
        print("\n========BANK MANAGEMENT SYSTEM=========")
        print("1. create Account")
        print("2. check balance")
        print("3. Display Account Details")
        print("4. Exit")
        choice = input("enter your choice")
        if choice == "1":
            acc_no = input("Enter Account Number:")
            name = input("enter customer name:")

            try:
                balance = float("enter initial balance:")
                bank.create_account(acc.no,name,balance)
            except:

    

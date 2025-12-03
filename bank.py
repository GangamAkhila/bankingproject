import random

class Bank:
    Holder_Details = []

    def create_new_Account(self):
        print("***===*** Welcome to Union Bank ***===***")

        new_Holder = {}
        new_Holder['Holder_Name'] = input('Enter Holder name: ')
        new_Holder['Aadhar_Number'] = input('Enter Aadhar number: ')
        new_Holder['Mobile'] = input('Enter Mobile number: ')
        new_Holder['IFSCCODE'] = 'IFSC05235'

        # Generate random 10-digit account number
        data = random.randint(1111111111, 9999999999)
        new_Holder['Account_Number'] = data

        Type_of_Acc = input("Select Account Type (Saving / Zero): ").lower()

        while True:
            if Type_of_Acc == 'saving':
                print('Your Account is Saving. You must deposit 500 rupees.')
                s_acc = int(input('Deposit 500 rupees: '))

                if s_acc == 500:
                    new_Holder['Sufficient_Balance'] = s_acc
                    break
                else:
                    print('==== Please deposit exactly 500 rupees to create account! ====')

            elif Type_of_Acc == 'zero':
                print('Your Account is Zero balance. Deposit 100 rupees.')
                s_acc = int(input('Deposit 100 rupees: '))

                if s_acc == 100:
                    new_Holder['Sufficient_Balance'] = s_acc
                    break
                else:
                    print('==== Please deposit exactly 100 rupees to create account! ====')

            else:
                print("Invalid account type. Choose Saving or Zero.")
                break

        Bank.Holder_Details.append(new_Holder)
        print("\nAccount Created Successfully!")
        print(Bank.Holder_Details)

    def Deposit(self):
        print('====== Welcome to Deposit option ======')
        n1 = input('Enter Holder name: ')
        n2 = int(input('Enter Account Number: '))
        n3 = int(input('Enter Deposit amount: '))

        for x in Bank.Holder_Details:
            if x['Holder_Name'] == n1 and x['Account_Number'] == n2:
                bal = x.get('Sufficient_Balance')
                x['Sufficient_Balance'] = bal + n3
                print("Deposit Successful!")
                print(Bank.Holder_Details)
                return

        print("Account not found.")

    def with_Draw(self):
        print('====== Welcome to Withdraw option ======')
        p1 = input('Enter Holder name: ')
        p2 = int(input('Enter Account Number: '))
        p3 = int(input('Enter amount to withdraw: '))

        for x in Bank.Holder_Details:
            if x['Holder_Name'] == p1 and x['Account_Number'] == p2:
                if x['Sufficient_Balance'] >= p3:
                    x['Sufficient_Balance'] -= p3
                    print(f"Withdrawal successful. Remaining Balance: {x['Sufficient_Balance']}")
                    return
                else:
                    print('Insufficient balance.')
                    return

        print('Account not found.')

    def Details(self):
        t1 = input('Enter Holder name: ')
        t2 = int(input('Enter Account Number: '))

        for x in Bank.Holder_Details:
            if x['Holder_Name'] == t1 and x['Account_Number'] == t2:
                print("----- Account Details -----")
                for a, b in x.items():
                    print(a, '==>', b)
                return

        print("Account not found.")

    def Check_Balance(self):
        t1 = input('Enter Holder name: ')
        t2 = int(input('Enter Account Number: '))

        for x in Bank.Holder_Details:
            if x['Holder_Name'] == t1 and x['Account_Number'] == t2:
                print('Balance ==> ', x['Sufficient_Balance'])
                return

        print("Account not found.")


# Main Menu
obj = Bank()

while True:
    print('''
----- Bank Menu -----
1) Create New Account
2) Deposit
3) Withdraw
4) Account Details
5) Check Balance
6) Exit
''')

    choice = input("Choose an option (1-6): ")

    if choice == '1':
        obj.create_new_Account()
    elif choice == '2':
        obj.Deposit()
    elif choice == '3':
        obj.with_Draw()
    elif choice == '4':
        obj.Details()
    elif choice == '5':
        obj.Check_Balance()
    elif choice == '6':
        print("Thank you for using the banking system.")
        break
    else:
        print("Invalid option. Please choose between 1 to 6.")


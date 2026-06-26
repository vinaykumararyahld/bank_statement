from account_operations import operations

def Bankstatement():
    bank = operations()

    while True:
        print("\n Bank Management System ")
        print()
        print("1. Create Account")
        print("2. View Accounts")
        print("3. Delete Account")
        print("4. Deposit Money")
        print("5. Withdraw Money")
        print("6. Check Balance")
        print("7. Exit")
        print()

        try:
            choice = int(input("Enter Your Choice: "))

            if choice == 1:
                accountno = int(input("Enter accountno : "))
                name = input("Enter your Full name: ")
                email = input("Enter your Email : ")
                balance = int(input("Enter the deposit rupee: "))
                bank.insert_account(accountno, name, email, balance)

            elif choice == 2:
                bank.view_accounts()

            elif choice == 3:
                accountno = int(input("Enter the account no you want to delete : "))
                bank.delete_account(accountno)

            elif choice == 4:
                accountno = int(input("Enter the accountno to deposit money : "))
                amount = int(input("Enter the amount : "))
                bank.deposit_money(accountno, amount)

            elif choice == 5:
                accountno = int(input("Enter the accountno to withdraw money : "))
                amount = int(input("Enter the amount to withdraw : "))
                bank.withdraw_money(accountno, amount)

            elif choice == 6:
                accountno = int(input("Enter the accountno to check balance : "))
                bank.check_balance(accountno)

            elif choice == 7:
                print("Exiting System. Thank you!")
                break

            else:
                print("Invalid Choice. Please try again.")

        except Exception as e:
            print("Error:", e)
            print("Invalid input, please try again.")


if __name__ == "__main__":
    Bankstatement()
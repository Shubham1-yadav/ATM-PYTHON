
print("================================")
print("       WELCOME TO ATM")
print("================================")

name = "Shubham"
pin = "1234"
balance = 50000.0

user_pin = input("Enter your ATM PIN: ")

if user_pin == pin:

    print("\nLogin Successful!")

    while True:

        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Account Details")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            print("Your balance is:", balance)

        elif choice == "2":

            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance = balance + amount
                print("Deposit successful!")
                print("New balance:", balance)
            else:
                print("Invalid amount!")

        elif choice == "3":

            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Invalid amount!")

            elif amount <= balance:
                balance = balance - amount
                print("Please collect your cash.")
                print("Remaining balance:", balance)

            else:
                print("Insufficient balance!")

        elif choice == "4":

            print("\nAccount Holder:", name)
            print("Account Balance:", balance)

        elif choice == "5":

            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice! Try again.")

else:

    print("Wrong PIN! Access Denied.")

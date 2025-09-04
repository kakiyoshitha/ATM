# Simple ATM Simulator in Python

# Initial balance
name="yoshitha"
balance = 5000
pin = "1234"

print("==== Welcome to Python ATM ====")
#name verification
user_name=input("enter your name")

# PIN verification
user_pin = input("Enter your 4-digit PIN: ")

if user_pin == pin:
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print(f"\nYour current balance is: ₹{balance}")

        elif choice == "2":
            amount = float(input("Enter amount to deposit: ₹"))
            balance += amount
            print(f"₹{amount} deposited successfully!")
            print(f"Updated balance: ₹{balance}")

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= balance:
                balance -= amount
                print(f"₹{amount} withdrawn successfully!")
                print(f"Updated balance: ₹{balance}")
            else:
                print("Insufficient balance!")

        elif choice == "4":
            print("Thank you for using Python ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

else:
    print("❌ Incorrect PIN. Access Denied!")



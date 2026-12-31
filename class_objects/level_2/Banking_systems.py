
def display_menu():
    print("1.Check Balance\n2.Deposit Money\n3.Withdraw Money\n4.Exit")
balance = 0
while (True):
    display_menu()
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Balance:", balance)
    elif choice ==2 :
        amount = int(input("Enter amount to deposit: "))
        balance += amount
        print("Your amount is deposited.")
    elif choice == 3:
        amount = int(input("Enter amount to withdraw: "))
        if balance >= amount:
            balance -= amount
            print("You withdraw Rs.", amount)
        else:
            print("Insufficient Balance.")
    elif choice == 4:
        print("Exit")
        break
    else:
        print("Invalid Choice, Try Again!")
        
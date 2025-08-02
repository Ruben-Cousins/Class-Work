"""
class Student:
    #Fields
    course = "IT"

    #Constructor
    def __init__(self, nme, sur, stdNo):
        #more fields
        self.name = nme
        self.surname = sur
        self.student_number = stdNo

        #method of Class
    def display_info(self):
        print(f"My name is {self.name} {self.surname}.")
        print(f"I am studying {self.course}.")
        print(f"I have a student number: {self.student_number}")


#objects of the class
obj1 = Student(nme="Ruben", sur="Cousins", stdNo="601299")
obj1.display_info()
"""


class BankAccount:
    def __init__(self, name, acc_num, bal=0.0):
        self.__name = name
        self.__account_number = acc_num
        self.__balance = bal

    def display_balance(self):
        print(f"Current balance: ${self.__balance:.2f}")

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"New balance: ${self.__balance:.2f}")
        else:
            print("Deposit amount should be more than 0.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"New balance: ${self.__balance:.2f}")
        else:
            print("Withdraw amount should be more than 0 and may not be more than the available funds.")


def show_menu():
    print("Bank system:")
    print("Please enter an option number from the menu below:")
    print("1) Create new account")
    print("2) Display balance")
    print("3) Deposit")
    print("4) Withdraw")
    print("5) Exit")
    menu_option = int(input("Enter option number: "))

    if menu_option == 1:
        name = input("Enter your account name: ")
        acc_num = input("Enter your account number: ")
        balance = float(input("Enter initial balance: "))
        account = BankAccount(name, acc_num, balance)
        accounts[acc_num] = account
        print("Account created successfully.")
        show_menu()

    elif menu_option == 2:
        acc_num = input("Enter account number to display balance: ")
        if acc_num in accounts:
            accounts[acc_num].display_balance()
            show_menu()
    elif menu_option == 3:
        acc_num = input("Enter account number to deposit into: ")
        if acc_num in accounts:
            deposit_amt = float(input("Enter amount to deposit: "))
            accounts[acc_num].deposit(deposit_amt)
            show_menu()


    elif menu_option == 4:
        acc_num = input("Enter account number to withdraw from: ")
        if acc_num in accounts:
            withdraw_amt = float(input("Enter amount to withdraw: "))
            accounts[acc_num].withdraw(withdraw_amt)
            show_menu()
        else:
            print("Account not found.")
            show_menu()

    elif menu_option == 5:
        print("Exiting the bank system.")
        exit(1)

    else:
        print("Invalid option number entered, please try again.")
        show_menu()


accounts = {}
show_menu()


































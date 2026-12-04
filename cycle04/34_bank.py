class BankAccount:
    def __init__(self, acc_no, name, acc_type, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount}. New Balance: ₹{self.balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient balance! Withdrawal failed.")
        else:
            self.balance -= amount
            print(f"Withdrew ₹{amount}. Remaining Balance: ₹{self.balance}")

    def display(self):
        print(f"\nAccount No: {self.acc_no}")
        print(f"Name: {self.name}")
        print(f"Account Type: {self.acc_type}")
        print(f"Current Balance: ₹{self.balance}")


acc1 = BankAccount(101, "Arjun", "Savings", 5000)

acc1.display()
acc1.deposit(2000)
acc1.withdraw(1500)
acc1.withdraw(7000)   

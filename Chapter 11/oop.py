# Four Main Pillars of OOP

# 1. Encapsulation 📦
# Meaning: Keep data and functions together inside one class.
class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount   

account = BankAccount(1000)
account.deposit(500)

print(account.balance)


# 2. Inheritance 👨‍👦
# Meaning: One class can reuse another class's features
class Animal:

    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    pass

dog = Dog()


dog.speak()
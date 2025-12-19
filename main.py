from account import BankAccount


def main():
    account1=BankAccount("name1",50000)
    deposit=account1.deposit(100)
    account1.withdraw(200)
    print(account1.initial_amount)

if __name__ == '__main__':
    main()
from accounts import BankAccount

ab = BankAccount("Вася", 19875462)
pb = BankAccount("Петя", 46484858, 5000)

ab.deposit(3200.50)
print(pb.withdraw(6000))
print(ab.info())
print(pb.info())
pb.withdraw(785.60)
print(ab.withdraw(3200.51))
print(ab.transfer_to(pb, 3200.50))


print(ab.info())
print(pb.info())
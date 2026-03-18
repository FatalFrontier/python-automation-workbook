" docstring "

def after_transaction(balance, transaction):
#    total = max(total, 0)
    if transaction > 0:
        total = balance + transaction
    elif transaction < 0:
        total = balance - (-transaction)
    if total < 0:
        total = 0
    print(total)

print('Enter balance:')
balance = int(input('>'))
print('Enter transaction:')
transaction = int(input('>'))
after_transaction(balance, transaction)

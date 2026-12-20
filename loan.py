

amount = float(input("Enter loan amount"))
years = int(input("Enter years to pay"))
month = years * 12

remaining_balance = amount
principal = amount / month 

total = 0
#for loop
print("MONTH\t|\tPAYMENT\t\t|\tINTEREST\t|\tPRINCIPAL\t|\tBALANCE\T|")
for count in range(1, month + 1):
    remaining_balance == principal
    interest = remaining_balance * 0.00256
    pay = interest + principal
    #print(count,round(pay,2), rount(interest, 2), round(principal,2), round(ramaining_balance,2))
    print(f"|{count}\t|\t{round(pay,2)}\t\t|\t {round(interest,2)}\t\t|\t{round(principal,2)}\t\t|\t {round(remaining_balance,2)}\t|")

print(total)
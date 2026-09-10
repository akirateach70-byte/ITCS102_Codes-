#Usage of Arithmetic Operators
#Peso Denominator
# money =5523
# 1000, 500, 200, 100, 50, 20, 10, 5, 1

#What operator / symbol did you use to solve the problem ?

money = int(input("Enter money to Deposit"))

# 1000 peso bills
thousand = money // 1000
thousand_sukli = money % 1000

# 500 peso bills
fivehundred = thousand_sukli // 500
fivehundred_sukli = thousand_sukli % 500

# 200 peso bills
twohundred = fivehundred_sukli // 200
twohundred_sukli = fivehundred_sukli % 200

# 100 peso bills
onehundred = twohundred_sukli // 100
onehundred_sukli = twohundred_sukli % 100

# 50 peso bills
fifty = onehundred_sukli // 50
fifty_sukli = onehundred_sukli % 50

# 20 peso bills
twenty = fifty_sukli // 20
twenty_sukli = fifty_sukli % 20

# 10 peso coins
ten = twenty_sukli // 10
ten_sukli = twenty_sukli % 10

# 5 peso coins
five = ten_sukli // 5
five_sukli = ten_sukli % 5

# 1 peso coins
one = five_sukli // 1


print("1000 peso bills:", thousand)
print("500 peso bills:", fivehundred)
print("200 peso bills:", twohundred)
print("100 peso bills:", onehundred)
print("50 peso bills:", fifty)
print("20 peso bills:", twenty)
print("10 peso coins:", ten)
print("5 peso coins:", five)
print("1 peso coins:", one)
#Global Freight Calculator

SenderName = "Aki"
ItemType = "Books"
IsFragile = False
Weight = 2.50 
Distance = 100
IsExpress = False
IsInternational = True

base_cost = (Weight * 2.50) + ( Distance * 0.15)

if (Weight <= 2.0 and distance <= 100 and not IsExpress and not IsInternational):
       Total = 0.00

elif (IsInternational and IsExpress):
       Total = (base_cost * 1.40) + 50

elif (IsExpress or (IsInternational and Weight > 20)):
       Total = (base_cost * 1.20) + 25

elif (Weight > 30 or Distance > 1000):
       Total = base_cost + 30


else:
       Total = base_cost

print("Sender:", SenderName)
print("Item:", ItemType)
print("Fragile:", IsFragile)
print("Weight:", Weight, "kg,", "Distance:", Distance, "km")
print("Express:", IsExpress, ", International:", IsInternational)
print("Total Shipping Cost:", (Total, 2))
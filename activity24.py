

gems = ["Quartz", "Pearl", "Lapiz", "Peridot", "Moonstone", "Sunstone", "Azurite"]
           #0        #1      #2        #3           #4          #5          #6......................

#dictionary
#key, value
gems_d = {"Radiant":"Quartz", "Graceful":"Pearl", "Mystical":"Lapiz", "Luminous":"Perodit", "Ethereal":"Moonstone", "Dazzling":"Sunstone", "Enigmatic":"Azurite"}

print(gems[7])

print(gems_d["mesmerizing..."])

#transversing a dictionary

for x, y in gems_d.items():
    print("key is ",x,"-- value is ", y)

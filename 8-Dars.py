shaxs = {
    "ism": "Abdulloh",
    "yosh": 13,
    "xobbi": "gaming"
}

print(shaxs["ism"])   
print(shaxs["yosh"])  


print(shaxs.get("maktab"))          
print(shaxs.get("maktab", "N/A"))   

shaxs["maktab"] = "5-Litsey"   
shaxs["yosh"] = 14             

shaxs = {"ism": "Abdulloh", "yosh": 13, "xobbi": "gaming"}

for kalit in shaxs:
    print(kalit, ":", shaxs[kalit])

# Aniqroq va chiroyli ko'rinishi (.items() bilan):
for kalit, qiymat in shaxs.items():
    print(kalit, ":", qiymat)

    shaxs = {"ism": "Alex", "yosh": 13, "xobbi": "gaming"}

for kalit in shaxs:
    print(kalit, ":", shaxs[kalit])

# Aniqroq va chiroyli ko'rinishi (.items() bilan):
for kalit, qiymat in shaxs.items():
    print(kalit, ":", qiymat)
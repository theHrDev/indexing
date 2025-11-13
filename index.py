names = ["Taye", "Kehinde","Tunde","Chinedu","Ajayi"]
for i in range(len(names)):
    if i == 2:
        continue
    print(f"The value {names[i]} is in position {i}")
    
print("\n")

names = ["Taye", "Kehinde","Tunde","Chinedu","Ajayi", "Taye"]
for i in range(len(names)):
    if names[i] == "Taye":
        # print(f"The value {names[i]} will be skipped")
        continue
    print(f"The value {names[i]} is in position {i}")

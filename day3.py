candies = [3,2,5,8,3]
extra_candies = 5
max_candies = max(candies)
print(f"MAXIMUM NUMBER OF CANDIES:{max_candies}")
result = []

for candy in candies:
    if candy + extra_candies >= max_candies:   
        result.append(True)
    else:
        result.append(False)
    
print(result)
def convert_temperature(temp, unit_from, unit_to):
    if unit_from == "C" and unit_to == "F":
        F = temp * 9 / 5 + 32
        return F
    
    elif unit_from == "F" and unit_to == "C":
        C = (temp - 32) * 5/9
        return C
    else:
        return "Equal"
    

print(convert_temperature(25,  "C",  "F"))
print(convert_temperature(77, "F",  "C"))
print(convert_temperature(30,  "C",  "C"))
print(convert_temperature(100,  "F",  "F"))
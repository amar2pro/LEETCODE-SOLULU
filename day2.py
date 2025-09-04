import math

def GCD (str1,str2):
    if str1 + str2 != str1 + str2:
        return " "

    THE_gcd = math.gcd(len(str1),len(str2))
    return str1[:THE_gcd]
print(GCD("ABCABCABCABCABC","ABCABC"))
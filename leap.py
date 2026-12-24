n = int(input("Entet the Number"))

def  leap_year(n):
    leap = False
    if n % 4 == 0:
     if n % 100 == 0: 
       if n % 400 == 0:
        leap = True
     else:
        leap = True  
    return leap

print(leap_year(n))


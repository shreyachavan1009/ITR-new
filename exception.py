
# EXCEPTION 
try :
    a = int(input("Enter a num"))
    b = int(input("Enter a num"))
    
    print(a/b)
except ZeroDivisionError :
    print("Division by zero ")
    

try:
    x = int(input("Enter a number: "))
    print(100 / x)

except Exception as e:
    print("Error:", e)
    





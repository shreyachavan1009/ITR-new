def add(a,b) :
    return a*b 
print(add(2,5))

'''
 syntax 
def function_name () :
    print()
    
'''
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(2))
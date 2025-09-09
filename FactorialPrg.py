#factorial prg
'''
def fact(n):
    if n < 2:
        return 1
    else:
        return n * (fact(n-1))

res = fact(5)
print("The factorial value ",res)
'''
def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    return fact

# Example usage
number = factorial(5)
print("Factorial of number is " ,number)
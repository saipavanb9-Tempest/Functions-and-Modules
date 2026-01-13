"""
# Default Argument
def add(a, b= 10):
    print(f"The sum of {a} and {b} is ")
    return a + b

result = add(10,5)
print(result)

result1 = add(10)
print(result1)

"""

def add(a, b = 10, c = 10):
    print(f"a: {a}, b: {b} and c: {c} ")
    return a + b + c

result = add(10,20,30)
print(result)

result1 = add(10)
print(result1)
# The non-default arguments should not follow default arguments

# Keyword arguments
result = add (a=5, c=9, b=17)
print(result)

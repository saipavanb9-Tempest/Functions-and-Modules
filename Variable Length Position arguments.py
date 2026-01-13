# *args

def add(*args):
    print(args, type(args))
    return sum(args)

result = add (10,70, 4,10,6)
print(result)


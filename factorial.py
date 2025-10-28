def factorial(x):
    """this ia a recursion function"""
    if x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1)
    print(factorial(5))
    print(factorial.__doc_)
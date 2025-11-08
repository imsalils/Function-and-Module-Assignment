def factorial(num):
    f=1
    while num>1:
        f=f*num
        num=num-1
    return f


n=int(input("Enter a number:"))
fact=factorial(n)
print(f"Factorial of {n} is :{fact}")
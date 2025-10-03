# this program for cheak prime number
n=int(input("enter number to cheak prime number:"))
if(n<=1):
    print("{} is invalid number".format(n))
else:
    result=True
    for i in range(2,n+2):
        if(n%i==0):
            result=False
            break
    if(result):
        print("{} is prime:".format(n))

    else:
        print("{} is not prime:".format(n))

        
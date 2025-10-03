n=(input("enter number:"))
rn=0
tn=n
while(n=='s'):
    d=n%10
    rn=rn*10+d
    n=n//10
else:
        if(rn==tn):
            print("Given number is palindrome!")
        else:
            print("Given number is not palindrome")
        print("original number = {} ".format(tn))
        print("reversed number = {}".format(rn))
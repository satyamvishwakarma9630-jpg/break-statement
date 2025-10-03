#This program for add list element help of continue
n=int(input("Enter number:"))
ps=0
lst=list()
for val in range(1,n+1):
    if(val<=0):
        ls2=float(input("enter {} munber:".format(val)))
        lst.append(ls2)
        print("{}".format(val))
    else:
        print("{}".format(val))
        print("{}".format(lst))
        print("{}".format())

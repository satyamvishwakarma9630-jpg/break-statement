#this program show vowel and conconent
line=input("Enter line :")
for v in line:
    if v not in['a','e','i','o','u','A','E','I','O','U']:
        continue
    else:
        print("{} and they have index={} ".format(v,line.index(v)))




x = int(input("enter a number"))

def poweroftwo(x):
    if x <= 1:
        print("the number is not the power of 2 ")
        return -1
    else :
        print("the number is not the power of 2")
    
    while (x%2==0):
        x /= 2
    if x ==1 :
         print("THE NUMBER IS POWER OF 2")
    else:
        print("th number is not the power of 2")
poweroftwo(x)

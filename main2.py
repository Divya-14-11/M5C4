x = int(input("enter a number"))

def poweroftwo(x):
    
    
    while (x%4==0):
        x /= 4
    if x ==1 :
         print("THE NUMBER IS POWER OF 4")
    else:
        print("the number is not the power of 4")
poweroftwo(x)
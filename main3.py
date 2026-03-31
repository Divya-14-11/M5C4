x = int(input("enter a number"))
if (x ==0):
    print("the number is not power of 2")
elif(x & (~(x - 1))) == x :
    print ("THE NUMBER IS POWER OF 2 ")
else:
    print ("THE NUMBER IS NOT THE POWER OF 2")
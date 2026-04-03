 #Power  Decimal  Binary             
 #(8^0)  1        `1`                
 #(8^1)  8        `1000`             
 #(8^2)  64       `1000000`          
 #(8^3)  512      `1000000000`       
 #(8^4)  4096     `1000000000000`    
 #(8^5)  32768    `1000000000000000` 
x = int(input("enter a number"))

if (x == 0):
    print("the number is not power of 8")

elif (x & (~(x - 1))) == x and ((x.bit_length() - 1) % 3 == 0):
    print("THE NUMBER IS POWER OF 8")

else:
    print("THE NUMBER IS NOT THE POWER OF 8")
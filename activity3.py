num = input("Enter a number: ")

length = len(num)

if length < 3:
 print("Number must have at least 3 digits.")
else:
 if length % 2 == 0:
     # Even number of digits → take 2 middle digits
     d1 = int(num[length // 2 - 1])
     d2 = int(num[length // 2])
     product = d1 * d2
     print("Middle digits:", d1, "and", d2)
 else:

     # Odd number of digits → take 1 middle digit

     d = int(num[length // 2])

     product = d

     print("Middle digit:", d)

 print("Product:", product)
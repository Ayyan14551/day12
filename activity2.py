ln=int(input("enter your lower range"))
un=int(input("enter your upper range"))
print("prime number between",ln,"and",un,"are")
for number in range(ln,un+1):
    if number > 1:
        for i in range(2,number):
            if(number%i)==0:
                break
        else:
          print(number)
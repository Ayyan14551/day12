string=input("enter your string:")
chrecter=input("enter the chrecter you need to find occerance of:")
i=0
count=0
while(i<len(string)):
    if(string[i]==chrecter):
        count=count +1
    i=i+1
print("the total number of time",chrecter,"has occered",count)
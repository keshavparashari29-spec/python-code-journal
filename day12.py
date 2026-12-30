#
n=int(input("enter the number for table::"))
i=1
while(i<11):
    print(n*i)
    i+=1


# 
for i in range(1,11):
     if(i%2==0):
         print("even numbers::",i)
     else:
         print("odd numbers::",i)


# panding example
n=int(input("enter the number:: "))
if(n%3==0):
     print("number is divisible by 3")
elif(n%5==0):
    print("number is divisible by 5 ")
elif(n%3==0 and n%5==0):
    print("number is divisible by 3 and 5")
else:
    print("it is not divisible by anyone")





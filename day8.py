marks=int(input("enter your marks::"))
if(marks>=90):
    if(marks<=100):
        print("your grade is , A")
    else:
        print("you enter wrong number")
elif(marks>=70):
    print("your grade is , B")
elif(marks>=50):
    print("your grade is , C")
elif(marks>=35):
    print("your grade is , D")
elif(marks>=0):
    print("your grade is , f")
else:
    print("invalid number")
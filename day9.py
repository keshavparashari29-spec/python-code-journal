
value=input("enter the charactor or number or special charactor::")

if(value.isalpha()):
    print("this is charator.")
elif(value.isdigit()):
    print("this is a number.")S
elif(value=="@"):
    print("this is a special charactor.")
else:
   print("you enter the wrong choice.")
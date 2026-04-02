# math=50
# name="sanika"
# pi=3.14
# result=True
# print(type(math))
# print(type(name))
# print(type(pi))
# print(type(result))

# math=50
# name="sanika"
# pi=3.14
# result=True
# print(id(math))
# print(id(name))
# print(id(pi))
# print(id(result))

# math=50
# chem=50
# print(id(math))
# print(id(chem))

# math=50
# chem=50
# phy=50
# hindi=40
# print(id(math))
# print(id(chem))
# print(id(phy))
# print(id(hindi))

# [[1,2,3],
#  [4,5,6],
#  [7,8,9]]
#  ----------
#  list[row][col]
#  list[0][0]=1
#  list[1][1]=5
#  list[2][2]=9
# if i==j:
#     sum+=i

# print(2+2)
# print("2"+"2")
# val1=int(input("Enter value of val1:"))#2
# val2=int(input("Enter value of val2:"))#4
# print(val1+val2)

# int()used to convert in integer
# print(int(3.14))
# print(int(10+5j))
# print(int(True))#=1
# print(int(False))#=0
# print(int("4.22"))
# print(int("4"))
# print(int("sanika"))
# we can not convert complex value to int
# we can not convert floating point value string to int
# can't convert string name  to int

# float()to convert
# print(float(3))
# print(float(50+2j))
# print(float(True))
# print(float(False))
# print(float(4.22))
# print(float("4"))
# print(float("name"))
# we can not convert complex value to float
# can't convert string name to float
 
# complex()used to convert
# print(complex(3))
# print(complex(12.5))
# print(complex(True))
# print(complex(False))
# print(complex("5"))
# print(complex("5.6"))
# # print(complex("name"))
# print(complex(5,-3))
# print(complex(True,False))

# bool()is used to convert
# print(bool(0))#False
# print(bool(15))#True
# print(bool(3.14))#True
# print(bool(0.0))#False
# print(bool(1+2j))
# print(bool(0+0j))
# print(bool(-1))
# print(bool(False))
# print(bool(True))
# print(bool("sanika"))True

# val1=int(input("Enter the value of val1:"))#100
# val2=int(input("Enter the value of val2:"))#200
# print("Before swapping val1=",val1,"val2=",val2)
# temp=val1 #temp=100
# val1=val2 #val1=200
# val2=temp#val=100
# print("Before swapping val1=",val1,"val2=",val2)

# a=100
# b=200
# print(input(a=a+b))
# print (input(b=a-b))
# print(=a-b)

# p1=int(input("Enter the marks of p1:"))
# p2=int(input("Enter the marks of p2:"))
# p3=int(input("Enter the marks of p3:"))
# total=p1+p2+p3
# percentage=total/3.0
# print("Total=",total)

# p_amount=int(input("Enter principal amount:"))
# roi=int(input("Enter Rate of interest:"))
# time=int(input("Enter the duration of loan amount:"))
# si=p_amount*roi*time/100
# print("simple interest=",si)

# height=float(input("Enter height of user in feet"))
# inch=height*12
# cm=inch*2.54
# print("inch",inch)
# print("centimeter",cm)

# num = 123 #num=321
# a = num % 10 #a=3
# num = num // 10 #num=12
# b = num % 10 #b=2
# c = num // 10 #c=1
# rev = a*100+b*10+c*1
# print(rev)

# num=123456
# a=num %100
# num = num//100
# b= num %100
# c= num // 100
# rev=a*1000+b*100+c*1
# print(rev)


# a=10
# b=10
# print(a is b)
# print(a is not b)

# name = "sanika"
# print("p"in name)
# print("s"in name)


# WAP to accept any one no and check pos,neg and zero
# no = int(input("Enter any one number:"))
# if no>0:
#     print("positive number")
# if no<0:
#     print("Negative number")
# if no==0:
#     print("number is zero")

# n1=int(input("Enter any one number:"))
# n2=int(input("Enter any one number:"))
# n3=int(input("Enter any one number:"))
# n4=int(input("Enter any one number:"))
# n5=int(input("Enter any one number:"))
# if n1>n2 and n1>n3 and n1>n4 and n1>n5:
#     print("n1 is greater=",n1)
# if n2>n1 and n2>n3 and n2>n4 and n2>n5:
#     print("n2 is greater=",n2)
# if n3>n1 and n3>2 and n3>n4 and n3>n5:
#     print("n3 is greater=",n3)
# if n4>n1 and n4>n2 and n4>n3 and n4>n5:
#     print("n4 is greater =",n4)
# if n5>n1 and n5>n2 and n5>n3 and n5>n4:
#     print("n5is greater =",n5)

# username = input("Enter username")
# password = input("Enter password")
# if username == password:
#     print('login successful')
# else:
#     print("Invalid credntial")

# WAP to accept phy,chem and maths subject marks calculate total and percentage and if percentage is greater than equal to 60 and gender is equal to male so he is eligible for placement else eligible for data entry job.

# phy = int(input("Enter Phy marks:"))
# chem = int(input("Enter chem marks:"))
# maths = int(input("Enter maths marks:"))
# total = phy + chem + maths
# percentage = total / 3.0
# gender = input("Enter gender (male/female): ").lower()
# print("Total Marks =", total)
# print("Percentage =", percentage)
# if percentage >= 60 and gender == "male":
#     print("Eligible for placement")
# else:
#     print("Eligible for data entry job")


# nested if else :#WAP to accept value ofA,B,C and find max value
# a=int(input("Enter the value of a:"))
# b=int(input("Enter the value of b:"))
# c=int(input("Enter the value of c:"))
# if a>b:
#     if a>c:
#       print("maximum value:",a)
#     else:
#        print("maximum value :",c)
# else:
#    if b>c:
#       print("maximum value:",b)
#    else:
#       print("maximum value:",c)

# day= input("Enter you day name:")
# if day =="saturday" or day == "SATURDAY" or day == "sunday" or day == "SUNDAY":
#     print("Weekend")
# else:
#     print("Working day")

# WAP to accept any one character from keyboard and check it is in upper case ,lowe case,digit and special symbol so print message with respect to enterd value
# ch = ord(input("Enter any character"))
# # ord function used to convert i ASCII code
# if ch>=65 and ch<=91:
#     print("your entered character is in upper case")
# elif ch>=97 and ch<=122:
#     print("your entered character is in lower case")
# elif ch>=48 and ch<=57:
#     print("your entered character is digit")
# else:
#     print("your enterd character is in special symbols")

# WAP for change calculation with respect to total amount
Amount = int(input("Please Enter Amount for withdraw:"))
print("100 notes =",Amount//100)
print("50 notes =",(Amount%100)//50)
print("20 notes=",((Amount %100)%50)//20)
print("10 notes =",(((Amount % 100)%50)%50)//10)
print("5 notes =",((((Amount % 100)%50)%20)%10)//5)



      



    
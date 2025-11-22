try:
    a = int(input("Enter a number"))
    print("The given number is" , a)
except ValueError as b:
    print("Error is " , b)
print("Thhis is the end of the programme")

#0 division error

try:
    a = int(input("Enter a number"))
    b = int(input("Enter a number to divide the first number with"))
    print("The result is - " , (a/b))
except ZeroDivisionError as c:
    print("The error is " , c)
except ValueError as d:
    print("The error is " , d)
except:
    print("Unknown error")
finally:
    print("This is the end of the division")

#Raise
a = int(input("Enter your age"))
if(a < 18):
    raise ValueError("age must be 18 or above")
else:
    print("You are authorised to do this ")

## ---> if else

# height = int(input("enter your height for security "))

# if(height>= 120):
#     print("you can do ")
# else:
#     print("you can not do ")


# # --->Nested if 


# height = int(input("enter your height for security "))

# if(height>= 120):
#     print("you can do ")
#     age = int(input("enter your age "))
#     if(age>= 18):
#         print("ticket is 18$")
#     elif age>=12:
#         print("ticket is $7")
#     else:
#         print("ticket is 10$")
# else:
#     print("you can not do ")




##--->   [Interactive Coding Exercise ]
# #   find enter year is leaf or not 


# year = int(input("enter the year to find leap or not :"))


# if  year % 4== 0:
#     if year % 100 == 0:
#        if year % 400 == 0:
#           print(f"{year} is leap year")
#        else:
#           print(f"{year} iis not leap year")
#     else:
#        print(f"{year} is leap year")
# else:
#   print(f"{year} is not leap  year")




# # ---> multiple if statement 

# height = int(input("enter your height for security "))

# if(height>= 120):
#     print("you can do ")
#     age = int(input("enter your age "))
#     if(age>= 18):
#         bill =12
#         print("ticket is 12$") 
#     elif age>=12:
#         bill=5
#         print("ticket is $5")
#     else:
#         bill=7
#         print("ticket is 7$")
    
#     wants_photo =input("do you want a photo taken ? Y or N ")
#     if wants_photo == "Y":
#         bill += 3
#         print("your final bill is ", bill)
#     else:
#         print(" your final bill is ", bill)

# else:
#     print("you can not do ")


##--->   [Interactive Coding Exercise ]
    # Pizza order 

            # Small Pizza: $15 
            # Medium Pizza: $20 
            # Large Pizza: $25

            # Pepperoni for Small Pizza: +$2 
            # Pepperoni for Medium or Large Pizza: +$3

            # Extra cheese for any size pizza: + $1

            # Example Input 

            # size = "L" 
            # add_pepperoni = "Y" 
            # extra_cheese = "N"


# print("WELCOME TO PIZZA DELIVRIES !")

# size = input("what sizw pizza do you want ?  s , m , l")
# add_pepperoni = input("do you want pepperoni ?  y , n")
# extra_cheese = input("do you want extra cheese ?  y , n")

# bill =0

# if (size == "s"):
#     bill +=15

# elif(size == "m"):
#     bill +=20

# elif(size == "l"):
#     bill += 25
 
# if add_pepperoni =="y":
    
#     if size=="s":
#         bill+=2
#     else :
#         bill+=3

# if extra_cheese == "y":
#     bill+=1
    
# print("total bill is $", bill)


# #--->   [Interactive Coding Exercise ]

    # love calculter 
print("welcome to the love calculater ")

name1 = input("what is your name ?")
name2 = input("what is their name ?")

name1 = name1.lower() 
name2 = name2.lower()


name =name1 + name2

t = name.count("t")
r = name.count("r")
u= name.count("u")
e = name.count("e")

true= t+r+u+e

l = name.count("l")
o = name.count("o")
v = name.count("v")


love =l+o+v+e


love_s = str(true) + str(love)
love_score = int(love_s)

if love_score <10 or love_score >90 :
    print(f"your score is  {love_score} ,you go together like coke and mentos ")

elif love_score>=40 and love_score <= 50:
    print(f"your score is {love_score} ,you are alright together")

else:
    print("your score is ",love_score)

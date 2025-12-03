import random

# random_number =random.randint(100, 300)
# print(random_number)

# random_float =random.random()
# print(random_float)


# ---> [interactive codeing exercise]


# randam_side = random.randint(0,1)

# if randam_side == 1:
#     print(" head")
# else:
#     print("ttails")


## --->  list 

# state_of_india_list = [ "Andhra Pradesh", "Karnataka", "Kerala", "Madhya Pradesh", "Gujarat", "Maharashtra", "Nagaland", "Haryana", "Himachal Pradesh", "Manipur", "Meghalaya", "Tripura", "Sikkim", "Arunachal Pradesh", "Mizoram", "Goa", "Chhattisgarh", "Uttarakhand", "Jharkhand", "Telangana" ]

# print(state_of_india_list[1])

# state_of_india_list[1] = "abnataka"
# print(state_of_india_list)

# state_of_india_list.append("gujrat")
# print(state_of_india_list)

# state_of_india_list.extend(["bihar", "daman"])
# print(state_of_india_list)


# ---> [interactive codeing exercise]

#      who will pay the bill

# name_string = input(" Give me everyone name ,sperated by a comma.")

# names = name_string.split(",")
# print(names)
# no =len(names)
# choise = random.randint(0,no - 1)

# print(f"{names[choise]} is going to buy the meal today !")



# ---> Nestef List

# fruis= ["Strawberries", "Spinach", "Kale", "Nectarines", "Apples", "Grapes", "Peaches", "Cherries", "Pears", "Tomatoes", "Celery", "Potatoes"]


# clean_fifteen  = ["Avocados", "Sweet corn", "Pineapples", "Cabbages", "Onions", "Sweet peas (frozen)", "Papayas", "Asparagus", "Mangoes", "Eggplants", "Honeydew melons", "Kiwis", "Cantaloupes", "Cauliflower", "Broccoli"]


# dirty_dozon = [fruis , clean_fifteen]
# print(dirty_dozon)






# ---> [interactive codeing exercise]

row1 = ["☠️","☠️","☠️"]
row2 = ["☠️","☠️","☠️"]
row3 = ["☠️","☠️","☠️"]

map= [row1 ,row2, row3]

print(f"{row1}\n{row2}\n{row3}")

position = input("where do you want to put the treasure?")

horizonal = int(position[0])
vertical = int(position[1])

selected_row = map[vertical-1]
selected_row[horizonal-1] = "X"

# map[vertical-1][horizonal-1] = "X"
print(f"{row1}\n{row2}\n{row3}")
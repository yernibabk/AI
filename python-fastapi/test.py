print("test")
print(2 + 2)
""""
variables
"""

cost = 10
tax_percent = 0.25
tax = cost * tax_percent
price = cost + tax

#print cost

print("cost", price)

'''
test comments
'''

First_name = "Yernibabu"
print("FirstName : " + First_name)

print(f"Hi {First_name}")

sentence = "Hi {} {}"
last_name = "Kommoju"
print(sentence.format(First_name, last_name))

age = input("Enter your age:")
print(age)

#Ask the user how many days until their birthday and print an approx number of weeks untill their
# birthday

days = int(input("How many days until your birthday? "))
print(round(days/7, 2))


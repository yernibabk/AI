user_dictionary = {
    "name": "Yernibabu Kommoju",
    "age": 38,
    "username": "codingwithYerni"
}

print(user_dictionary)
print(user_dictionary.get("username"))
user_dictionary["married"] = True
print(user_dictionary)
user_dictionary.pop("age")
print(user_dictionary)  
#user_dictionary.clear()
#print(user_dictionary)

for k, v in user_dictionary.items():
    print(k,v)

user_dictionary2 = user_dictionary.copy()
user_dictionary2.pop("married")
print(user_dictionary2)

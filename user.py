import os
fav_quote = input("enter your favorite quote: ")
file_name = input("enter the file name you want to store your favorite quote: ")

if not file_name.endswith(".txt"):
	file_name += ".txt"

with open(file_name, "w") as user:
    user.write(fav_quote)

with open(file_name, "r") as user:
    content = user.read()
print()
print(content)













    

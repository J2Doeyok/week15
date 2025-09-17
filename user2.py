import os

#To Prompt user for favorite quote
fav_quote = input("Enter your favorite quote: ")

while True:
    # Prompt user for filename
    filename = input("Enter the filename to save your quote: ")

    #To  Split filename into root and extension
    root, extension = os.path.splitext(filename)

    # To Check if extension was provided
    if extension == "":
        print("Error: You must provide a file with '.txt' extension.\n")
        continue  # ask again

    # To Check if extension is .txt
    if extension.lower() != ".txt":
        print("Error: Only '.txt' files are allowed.\n")
        continue

    # Valid filename breaks out of the loop
    break

# To Write the quote to the file

with open(filename, "w") as user2:
    user2.write(fav_quote)

# To Read the content back and print

with open(filename, "r") as user2:
    content = user2.read()
    print(f"Content of the file is: {content}")



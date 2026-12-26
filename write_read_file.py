# Open a file in write mode ('w'). This creates the file if it doesn't exist.
file = open("example.txt", "w")


# Write content to the file
file.write("Hello, World!\n")
file.write("This is a sample text file created using Python.")


# Close the file to save changes and free up resources
file.close()


print("File created and written successfully.")


# Open a file in read mode ('r')
file = open("example.txt", "r")


# Read content of the file and print it
content = file.read()
print(content)


# Close the file and free up resources
file.close()

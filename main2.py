num = int(input("Enter a number: "))
binary = bin(num)[2:]

reversed_binary = binary[::-1]

new_number = int(reversed_binary, 2)

print("Original binary :", binary)
print("Reversed binary :", reversed_binary)
print("New number      :", new_number)
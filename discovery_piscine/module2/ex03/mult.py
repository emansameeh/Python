first_number=int(input("Enter the first number: "))
secound_number=int(input("Enter the secound number: "))

result=first_number * secound_number

print(first_number, "*" , secound_number , "=" , result)

if result< 0:
    print("The result is negative.")
elif result > 0:
    print("The result is positive.")
else: 
    print("The result is positive and negative.")

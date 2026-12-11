try:
    user_input = int(input("Enter the number : "))


except ValueError:
    print("Enter a valid input")

else:
    user_input += 1
    print("Updated Number : ", user_input)
# 📱 Phone Number Formatter
#
# 1. Ask the user to enter a U.S. phone number in **any format**.
# 2. Use .strip() to remove any leading/trailing spaces.
# 3. Replace common separators (-, (, ), .) with spaces.
# 4. Use .split() to break into chunks, then .join() to merge the digits.
# 5. Check if the cleaned number has **exactly 10 digits**.
# 6. If yes, format it like this: (123) 456-7890
# 7. If not, print an error message: "Please enter exactly 10 digits."

def phone_num():
    user_number = input("Enter your phone number: ")
    for character in user_number:
        if character == "-" or character == "." or character == ",":
            character.replace(character, " ")
        if len(user_number) != 10:
            print(f"Please enter exactly 10 digits")
            break
        else:
            print(f"({user_number[0:3]}) {user_number[3:6]}-{user_number[6:10]}")
            break

phone_num()
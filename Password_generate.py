# Secret Password Generator

import string
import secrets


# Character pool for password generation
character_pool = (
    string.ascii_letters
    + string.digits
    + string.punctuation
)


while True:
    print("\n========== PASSWORD GENERATOR ==========")
    print("1. Generate Password")
    print("2. Exit")

    choice = input("Enter your choice (1/2): ")

    if choice == "1":

        # Get password length
        password_length = input(
            "Enter the desired password length (15-64): "
        )

        try:
            # Validate numeric input
            if not password_length.isdigit():
                raise ValueError(
                    "Password length must be a number."
                )

            # Convert string to integer
            password_length = int(password_length)

            # Validate password length
            if password_length < 15 or password_length > 64:
                raise ValueError(
                    "Password length must be between 15 and 64 characters."
                )

            # Collection for generated characters
            password = []

            # Generate password characters
            for _ in range(password_length):
                char = secrets.choice(character_pool)
                password.append(char)

            # Convert list of characters into a string
            generated_password = "".join(password)

            print("\nGenerated Password:", generated_password)

        except ValueError as e:
            print("Error:", e)

    elif choice == "2":
        print("Password Generator closed.")
        break

    else:
        print("Invalid choice. Please enter 1 or 2.")
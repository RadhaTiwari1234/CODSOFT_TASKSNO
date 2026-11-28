# ==========================================
# CODSOFT TASK 3 - PASSWORD GENERATOR
# ==========================================

import string
import secrets


def generate_password():

    print("\n================================")
    print("      PASSWORD GENERATOR")
    print("================================")

    try:

        length = int(input("\nEnter password length: "))

        if length < 8:
            print("Password length must be at least 8!")
            return

        if length > 128:
            print("Password length cannot exceed 128!")
            return

        # Available characters
        uppercase = string.ascii_uppercase
        lowercase = string.ascii_lowercase
        numbers = string.digits
        symbols = string.punctuation

        all_characters = (
            uppercase + lowercase + numbers + symbols
        )

        # Ensure all character types are included
        password = [
            secrets.choice(uppercase),
            secrets.choice(lowercase),
            secrets.choice(numbers),
            secrets.choice(symbols)
        ]

        # Fill remaining password length
        for i in range(length - 4):
            password.append(
                secrets.choice(all_characters)
            )

        # Shuffle password characters securely
        secrets.SystemRandom().shuffle(password)

        final_password = "".join(password)

        print("\nYour generated password is:")
        print(final_password)

        print("\nPassword generated successfully!")

    except ValueError:

        print("Please enter a valid number!")


# Main program
while True:

    generate_password()

    choice = input(
        "\nGenerate another password? (yes/no): "
    ).lower()

    if choice != "yes":
        print("\nThank you for using Password Generator!")
        break
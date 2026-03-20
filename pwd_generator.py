import random
import string

def generate_password(length=12, use_digits=True, use_special=True):
    # Base characters (letters)
    characters = string.ascii_letters

    # Add digits if selected
    if use_digits:
        characters += string.digits

    # Add special characters if selected
    if use_special:
        characters += string.punctuation

    if length < 4:
        return "Password length should be at least 4!"

    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def main():
    print("🔐 Password Generator")

    try:
        length = int(input("Enter password length: "))
        use_digits = input("Include digits? (y/n): ").lower() == 'y'
        use_special = input("Include special characters? (y/n): ").lower() == 'y'

        password = generate_password(length, use_digits, use_special)
        print(f"\nGenerated Password: {password}")

    except ValueError:
        print("❌ Please enter a valid number!")


if __name__ == "__main__":
    main()

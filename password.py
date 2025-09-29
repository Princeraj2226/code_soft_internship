import random
import string

def generate_password(length):
    if length < 4:
        return "Password length should be at least 4 for good security."

    # Define character pools
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation

    # Combine all characters
    all_chars = lowercase + uppercase + digits + special_chars

    # Ensure the password contains at least one of each type
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special_chars)
    ]

    # Fill the rest of the password length with random characters
    password += random.choices(all_chars, k=length - 4)

    # Shuffle the list to randomize character positions
    random.shuffle(password)

    # Convert list to string and return
    return ''.join(password)

def main():
    print("🔐 Password Generator 🔐")
    try:
        length = int(input("Enter desired password length: "))
        password = generate_password(length)
        print(f"\nGenerated Password: {password}")
    except ValueError:
        print("❌ Please enter a valid number.")

if __name__ == "__main__":
    main()

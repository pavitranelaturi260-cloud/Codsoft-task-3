# password_generator.py
import random
import string

def generate_password():
    print("===== PASSWORD GENERATOR =====")
    
    try:
        length = int(input("Enter the desired password length: "))
        if length <= 0:
            print("Length must be greater than 0.")
            return
        
        # Define character sets
        letters = string.ascii_letters     # a-z + A-Z
        digits = string.digits            # 0-9
        symbols = string.punctuation      # special characters

        # Combine all for complexity
        all_chars = letters + digits + symbols

        # Ensure password contains at least one of each (optional)
        password = [
            random.choice(letters),
            random.choice(digits),
            random.choice(symbols)
        ]

        # Fill remaining characters randomly
        password += random.choices(all_chars, k=length - len(password))

        # Shuffle to remove predictable pattern
        random.shuffle(password)

        # Join into a string
        password_str = ''.join(password)

        print(f"Generated Password: {password_str}")

    except ValueError:
        print("Invalid input. Please enter a number.")

if __name__ == "__main__":
    generate_password()

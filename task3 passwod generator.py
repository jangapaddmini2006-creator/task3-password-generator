import random
import string

def generate_password(length, use_lowercase, use_uppercase, use_digits, use_symbols):
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation
    
    # Create the character pool based on user preferences
    char_pool = ""
    if use_lowercase:
        char_pool += lowercase
    if use_uppercase:
        char_pool += uppercase
    if use_digits:
        char_pool += digits
    if use_symbols:
        char_pool += symbols
    
    # Check if at least one character type is selected
    if not char_pool:
        return None  # Return None if no character types are selected
    
    # Ensure at least one character of each selected type
    password = []
    if use_lowercase:
        password.append(random.choice(lowercase))
    if use_uppercase:
        password.append(random.choice(uppercase))
    if use_digits:
        password.append(random.choice(digits))
    if use_symbols:
        password.append(random.choice(symbols))
    
    # Fill the remaining length with random characters from the pool
    for _ in range(length - len(password)):
        password.append(random.choice(char_pool))
    
    # Shuffle the password
    random.shuffle(password)
    
    return ''.join(password)

def get_yes_no_input(prompt):
    while True:
        response = input(prompt).strip().lower()
        if response in ['y', 'n']:
            return response == 'y'
        print("Please enter 'y' for yes or 'n' for no.")

def main():
    try:
        # Get password length
        length = int(input("Enter desired password length (minimum 8): "))
        if length < 8:
            print("Password length must be at least 8 characters!")
            return
        
        # Get user preferences for character types
        use_lowercase = get_yes_no_input("Include lowercase letters? (y/n): ")
        use_uppercase = get_yes_no_input("Include uppercase letters? (y/n): ")
        use_digits = get_yes_no_input("Include digits? (y/n): ")
        use_symbols = get_yes_no_input("Include symbols? (y/n): ")
        
        # Check if at least one character type is selected
        if not (use_lowercase or use_uppercase or use_digits or use_symbols):
            print("Error: You must select at least one character type!")
            return
        
        # Generate and display password
        password = generate_password(length, use_lowercase, use_uppercase, use_digits, use_symbols)
        if password:
            print(f"Generated Password: {password}")
        else:
            print("Error: Unable to generate password with the given settings.")
            
    except ValueError:
        print("Please enter a valid number for password length!")

if __name__ == "__main__":
    main()

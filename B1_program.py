import random
import string

def generate_password():
    length = 12         # Fixed length for the password. You can change it if you like. 
    password = None    # ToDo 
    
    '''
    # ToDo:
    # Code for at least three rule (criteria) to create a strong password.
    # You can use Python's built-in functions and modules for help. 
    '''
    # YOUR CODE GOES HERE
    
    #Getting all needed characters
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    special_chars = string.punctuation
    digits = string.digits
    all_chars = lowercase + uppercase + special_chars + digits
    
    #Ensuring the password conatining at least one letter from each type
    password = random.choice(lowercase) + random.choice(uppercase) + random.choice(special_chars) + random.choice(digits)
    
    #Complete that remaing password
    for _ in range(length - 4):
        password += random.choice(all_chars)
    
    #Shuffle it for more randomness
    passwordList = list(password)       #first, convert it to list to shuffle method
    random.shuffle(passwordList)
    password_str = "".join(passwordList)    #second, make it string again by .join method
    
    return password_str


'''
# Do not change the code below
'''
# Generate a password that meets the criteria
password = generate_password()
print(password)

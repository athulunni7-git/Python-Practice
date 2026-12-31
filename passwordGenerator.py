import random
import string

pass_length = int(input("Enter Password Length"))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(pass_length):
    
    password += random.choice(characters)
    
print(password)
 
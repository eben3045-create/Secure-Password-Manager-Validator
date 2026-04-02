
user_login = {}

def get_username():
    print("\n" + "-"*10 + " 🔐 Register " + "-"*10)
    while True:
        username = input("Choose a username: ")
        if username in user_login:
            print("That username is taken. Try again.")
        else:
            return username

def get_password():
    while True:
        password = input('Create a Strong Password: ')

        #Validate length, loop if too short
        if len(password) < 6:
            print("Password Too Short Try, again.")
            continue
            
        #Create variables
        score = 0
        upper = 0
        digit = 0
        special = 0
        length = 0
        special_chars = "!@#$%^&*()-_=+[]{}|;:,.<>?/"

        #iterate through password fo char types
        for char in password:
            if char.isupper():
                upper += 2  
            elif char.isdigit():
                digit += 2
            elif char in special_chars:
                #special chars more difficult to guess
                special += 3 

        #1 point for every char after 6   
        if len(password) > 6:
            length += len(password) - 6

        #Total all scores
        score += upper + digit + special + length
        
        # Check Strength Rank
        if score >= 20:
            rank = "ULTRA STRONG"
        elif score >= 12:
            rank = "Strong"
        elif score >= 10:
            rank = "Medium"
        else:
            rank = "Weak"

        print(f"Password Score: {score} | Password Strength: {rank}")

        # Only accept Medium or higher
        if rank != 'Weak':
            print("Password accepted!")
            return password
        else:
            print("Your password is too weak. Please try again with more symbols, caps, or length.")
        

def login():
    failed_login = 0
    while True:
        print("\n" + "-"*10 + " 🔑 Login " + "-"*10)
        username_login = input("Enter Username: ")
        if username_login not in user_login:
            print('❌ Incorrect Username')
            continue
            
        password_login = input("Enter Password: ")
        #Does typed password match the one in the dictionary
        if password_login == user_login[username_login]:
            print('✅ Login Accepted! Welcome back.')
            break 
        else:
         #Add security, Max 3 attempts
            failed_login += 1
            print(f'Failed Attempts:', failed_login, 'You have', 3 - failed_login , '| Attempt remaining')

        if failed_login >= 3:
            print('You have been locked out of the account 🔐')
            return

#Encrypt passwords in file
def caesar_cipher(pw):
    encrypted_text = ""
    alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789?!@#$%^&*()'

    for char in pw:
        if char in alphabet:
            #Find and move the position of the character
            pos = alphabet.index(char)
            new_pos = (pos + 3) % len(alphabet)
            encrypted_text += alphabet[new_pos]
        else:
            #keep unrecognised charactors the same
            encrypted_text += char
    return encrypted_text


#create file for passwords
def add_file(name, shifted_password):
    with open('password1.txt', 'a') as f:
        f.write(f'{name}|{shifted_password}\n')


#option to view file (not called)
def veiw_file(name , pw):

    with open('password1.txt', 'r') as f:
        for line in f.readlines():
           print(line.rstrip()) 

 
#Insert user/pass into dictionary + run functions            
name = get_username()
pw = get_password()
user_login[name] = pw
shifted_password = caesar_cipher(pw)
add_file(name,shifted_password)
login()
        


        



     


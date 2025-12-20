import json
import hashlib

numbers = []
blacklist = ["hacker", "user" , "admin" , "anonymous"]
user_name = ""
password = ""
file_path = "C:/Users/DELL/Downloads/Tarun Study/List and loops/user_login.json"

with open(file_path, "r") as file:
    data = json.load(file)
    password = data["pass"]
    user_name = data["user"]
   
def login():

    attempts = 0
    while attempts < 3:
        avl_attempts = 2 - attempts
        try:
            user_name_enter = input("Pls Enter the username: ")
    
            if user_name_enter == user_name:
                attempts = 0
                try:
                    while attempts < 3:
                        avl_attempts = 2 - attempts
                        
                        user_pass_enter = input("Pls Enter the password: ")
                
                        if hashlib.sha256(user_pass_enter.encode()).hexdigest() == password:
                            
                            print(f"{user_name_enter} welcome")
                            runinng()
                
                        else:
                            print("Enter a valid pass")
                            print(f"{avl_attempts} attempts is available")
                            attempts += 1
                except Exception:
                    print("Pls try again found some error") 
            
            elif user_name_enter in blacklist:
                print("you are baned.....")
                break
            
            else:
                print("Pls enter the valid username")
                print(f"{avl_attempts} is available")
                attempts += 1
        except Exception:
            print("Pls try again found some error")            
    
def runinng():
    global numbers
    try:
        option_num = 1
        terminal_options = ["help" , "about" , "exit" , "change login","For add numbers(ex. sum 10 29 28)"]
        for option in terminal_options:
            print(f"{option_num}. {option}")
            option_num += 1
            
        while True:    
                
            Terminal = input("Ghost~Terminal> ").lower().split()
            
            match Terminal:
                case "help":
                    print("----------Shadow Terminal help center----------")
                case "about":
                    print("Shadow Terminal made by The Silent Ghost (Tarun Chaudhary Dev)")
                case "exit":
                    print("Shadow Terminal is closing")
                    break
                case ["change", "login"]:
                    print("1. username")
                    print("2. password")
                
                    change_input = input("Enter you want to change: ").lower()

                    match change_input:
                        case "password":
                            pass_change()
                            
                        case "username":
                            username_change()
                            
                        case _:
                            print("pls chose valid option")
                
                case["sum",* numbers ]:
                    calculator()
                    
                case _:
                    print("Pls enter valid option")
                
    except Exception:
        print("Pls try again later found some error")    
      
def pass_change():
    global data
    global password 
    attempts = 0
    global file_path
    while True:
        pass_match = input("Enter your old pass: ")
    
        if hashlib.sha256(pass_match.encode()).hexdigest() == password:
            new_pass = input("Enter new password: ") 
        
            while attempts < 3:
                confirm_pass = input("Confirm new password: ")
        
                if confirm_pass == new_pass:
                    data["pass"] = hashlib.sha256(new_pass.encode()).hexdigest()
                    
                    with open(file_path, 'w') as file:
                        json.dump(data, file)
                    print("password change successfully")
                    
                    return
        
                else:
                    print("Password not match")  
                    attempts += 1 

        else:
            print("Pls Enter a valid old password")

def username_change():
    global data
    global user_name 
    global password
    attempts = 0
    global file_path
    while True:
        pass_match = input("Enter your old pass: ")
    
        if hashlib.sha256(pass_match.encode()).hexdigest() == password:
            new_username = input("Enter new username: ") 
        
            while attempts < 3:
                confirm_username = input("Confirm new username: ")
        
                if confirm_username == new_username:
                    data["user"] = new_username
                    
                    with open(file_path, 'w') as file:
                        json.dump(data, file)
                    print("Username change successfully")
                    
                    return
        
                else:
                    print("Password not match")  
                    attempts += 1 

        else:
            print("Pls Enter a valid old password")

def calculator():
    global numbers 
   
    numbers_list = [int(n) for n in numbers]
    
    result = sum(numbers_list)  
    
    print(result)
                        
login()

user_name = "silentghost"
password = "Ghost@2026"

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
                
                        if user_pass_enter == password:
                            
                            print(f"{user_name_enter} welcome")
                            runinng()
                
                        else:
                            print("Enter a valid pass")
                            print(f"{avl_attempts} attempts is available")
                            attempts += 1
                except Exception:
                    print("Pls try again found some error") 
            
            else:
                print("Pls enter the valid username")
                print(f"{avl_attempts} is available")
                attempts += 1
        except Exception:
            print("Pls try again found some error")            
    
def runinng():
    try:
        option_num = 1
        terminal_options = ["help" , "about" , "exit"]
        for option in terminal_options:
            print(f"{option_num}. {option}")
            option_num += 1
            
        while True:    
                
            Terminal = input("Ghost~Terminal> ").lower()
            
            if Terminal == "help":
                print("----------Shadow Terminal help center----------")
                
            elif Terminal == "about":
                print("Shadow Terminal made by The Silent Ghost (Tarun Chaudhary Dev)")
                
            elif Terminal == "exit":
                print("Shadow Terminal is closing")
                break
            
            else:
                print("Pls enter valid option")
                
    except Exception:
        print("Pls try again later found some error")    
        
login()
      
            

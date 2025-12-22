import security_engine
import terminal_tools

def run_terminal():

    option_num = 1
    terminal_options = ["help" , "about" , "exit" , "change login","For add numbers(ex. sum 10 29 28)","For write note(ex. note i am the silent ghost)", "For read note(note read)"]
    for option in terminal_options:
        print(f"{option_num}. {option}")
        option_num += 1
    try:        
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
                            security_engine.pass_change()
                            
                        case "username":
                            security_engine.username_change()
                            
                        case _:
                            print("pls chose valid option")
                
                case["sum",* numbers ]:
                    terminal_tools.calculator(numbers)
                
                case"note",* note_data:
                    
                    if "read" in note_data:
                        terminal_tools.note_viewer()
                        
                    else:
                        terminal_tools.note_taker(note_data)
                        
                case _:
                    print("Pls enter valid option")
                
    except Exception:
        print("Pls try again later found some error") 

if __name__ == "__main__":   
    if security_engine.login():
        run_terminal()
    
    else:
        print("🛑 Access Denied. System Locking...")  

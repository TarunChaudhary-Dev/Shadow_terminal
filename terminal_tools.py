file_path_note = "C:/Users/DELL/Downloads/Tarun Study/List and loops/user_note.txt"

def calculator(user_input):
   
    numbers_list = [int(n) for n in user_input]
    
    result = sum(numbers_list)  
    
    print(result)

def note_taker(user_note):
    
    notes = ""
    for note in user_note:
        notes += note + " "
        
        
    with open(file_path_note, "a") as file:
        file.write(str(notes + "\n"))

def note_viewer():
    
    with open(file_path_note, "r") as file:
        note_view = file.read()
        print(note_view)
                                   
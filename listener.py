from pynput import keyboard as kb
import time, subprocess, json

letters = []
running = None
last_key_pressed = None
timeout_buffer = 3.000

with open('valid_commands.json', 'r') as c_list:
    valid_commands = json.load(c_list)

def on_key_press(key):
    global last_key_pressed 
    global letters
    global running
    if hasattr(key, "char"):
        if last_key_pressed is not None:
            current_time = time.time()
            last_key_pressed = current_time 
            letters.append(key.char)
    elif key == kb.Key.esc:
        letters = []
        running = None
    else:
        print("Key type not allowed")


def command_executor(word):
    if word in valid_commands:
        #subprocess.run(valid_commands[word]) removed temporarily for debugging
        print(valid_commands[word] + '\n') #right now only prints to debug
    else:
        print("Invalid or Unknown Command")

def command_adding_screen():
    custom_command = input("Enter a custom Command:\n")
    output = input("Input the result to see:\n")
    valid_commands[custom_command] = output
    with open('valid_commands.json', 'w') as file:
        json.dump(valid_commands, file) 

def command_removal_screen():
    delete_this_command = input("Enter the name of the command you want to delete:\n")
    if delete_this_command in valid_commands:
        valid_commands.pop(delete_this_command)
        with open('valid_commands.json', 'w') as file:
            json.dump(valid_commands, file)
        print("Command Deleted\n")
    else:
        print('Command Not Found in Valid Commands\n')

def main_menu():
    global last_key_pressed
    print('current screen: Main Menu')
    print("Select what to do: \n1] Start Key Capture \n2] Add Commands\n3] Remove Commands\n4] View Valid Commands\n")
    user_pref = input()
    try:
        user_pref = int(user_pref)
    except:
        print("Enter a Valid Value\n")
        time.sleep(1)
    else:
        if user_pref == 1:
            kb.listener = kb.Listener(on_press=on_key_press)
            print("Started Capturing")
            kb.listener.start()
            current_time = time.time()
            last_key_pressed = current_time
            return True
        elif user_pref == 2:
            command_adding_screen()
        elif user_pref == 3:
            command_removal_screen()
        elif user_pref == 4:
            print(f"\n {valid_commands}")

while True:
    while running == None :
        running = main_menu()

    while running == True:
        if last_key_pressed == None:
            continue
        else:
            time_difference = time.time() - last_key_pressed
            if time_difference >= timeout_buffer:
                if not letters:
                    print("No Command Entered, Resetting Time")
                    last_key_pressed = time.time()
                    continue
                else:
                    word  = "".join(letters)
                    print("Entered Code: " + word)
                    command_executor(word)
                    letters = []
                    last_key_pressed = time.time()
    kb.listener.stop()
    kb.listener.join()
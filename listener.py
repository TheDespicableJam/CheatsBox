from pynput import keyboard as kb
import time, subprocess

letters = []
running = None
last_key_pressed = None
timeout_buffer = 3.000
valid_commands = {
        "imbadatmaths" : "calc.exe",
        "ishouldnotethisdown" : "notepad.exe",
        "wheresthatfile" : "explorer.exe"
    }

def on_key_press(key):
    global last_key_pressed 
    if hasattr(key, "char"):
        if last_key_pressed is not None:
            current_time = time.time()
            last_key_pressed = current_time 
            letters.append(key.char)
    else:
        print("Key type not allowed")


def command_executor(word):
    if word in valid_commands:
        #subprocess.run(valid_commands[word]) removed temporarily for debugging
        print(valid_commands[word]) #right now only prints to debug
    else:
        print("Invalid or Unknown Command")

def command_adding_screen():
    custom_command = input("Enter a custom Command:\n")
    output = input("Input the result to see:\n")
    valid_commands[custom_command] = output
    print(valid_commands) #for debugging only

def main_menu():
    global last_key_pressed
    print('current screen: Main Menu')
    print("Select what to do: \n1] Start Key Capture \n2] Add/Remove Commands\n")
    user_pref = input()
    try:
        user_pref = int(user_pref)
    except:
        print("Enter a Valid Value\n")
        time.sleep(1)
    else:
        if user_pref == 1:
            print("Started Capturing")
            kb.listener.start()
            current_time = time.time()
            last_key_pressed = current_time
            return True
        elif user_pref == 2:
            command_adding_screen()


kb.listener = kb.Listener(
    on_press=on_key_press
)


while running != True :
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
                running = False



kb.listener.stop()
kb.listener.join()
command_executor(word)
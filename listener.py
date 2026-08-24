from pynput import keyboard as kb
import time

letters = []
running = True
last_key_pressed = None
time_difference = None

def on_key_press(key):
    global last_key_pressed 
    if hasattr(key, "char"):
        current_time = time.time()
        if last_key_pressed is not None:
            time_difference = current_time - last_key_pressed 
            print(f"time since last key press {time_difference} ")
            last_key_pressed = current_time
            letters.append(key.char)
        elif key.char == "p":
            last_key_pressed = current_time 
            print("Initiated Key Capture")
    else:
        print("Key type not allowed")
    

kb.listener = kb.Listener(
    on_press=on_key_press
)

print("started Listener")
kb.listener.start()
while running == True:
    if last_key_pressed == None:
        continue
    else:
        time_difference = time.time() - last_key_pressed
        if time_difference >= 5.000:
            seperator = ""
            word  = seperator.join(letters)
            print("Entered word: " + word)
            running = False
kb.listener.stop()
kb.listener.join()
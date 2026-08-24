from pynput import keyboard as kb
import time

letters = []
last_key_pressed = None

def on_key_press(key):
    global last_key_pressed
    if hasattr(key, "char"):
        current_time = time.time()
        if last_key_pressed:
            time_difference = current_time - last_key_pressed 
            print(f"time since last key press {time_difference} ")
            last_key_pressed = current_time
            letters.append(key.char)
        else:
            last_key_pressed = current_time 
            print("Initial Time Set")
    else:
        print("Key type not allowed")
    

kb.listener = kb.Listener(
    on_press=on_key_press
)

print("started Listener")
kb.listener.start()

time.sleep(30)
print('time up')
kb.listener.stop()
kb.listener.join()
seperator = ""
word  = seperator.join(letters)
print("Entered word: " + word)

from pynput import keyboard as kb
import time

letters = []
def on_key_press(key):
    if hasattr(key, "char"):
        letters.append(key.char)
    else:
        print("Key type not allowed")
    

kb.listener = kb.Listener(
    on_press=on_key_press
)

print("started Listener")
kb.listener.start()

time.sleep(5)
print('time up')
kb.listener.stop()
kb.listener.join()
seperator = ""
word  = seperator.join(letters)
print("Entered word: " + word)

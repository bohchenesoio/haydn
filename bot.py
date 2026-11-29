import telebot
import time
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

messaggi = [
    'Qual è il suo ruolo nella storia della musica?\n\nSono considerato il "padre della sinfonia e del quartetto d\'archi".',
    'Dove è nato e quando?\n\nRohrau, Austria, nel 1732.',
    'Dove ha lavorato per 30 anni?\n\nAl servizio della famiglia Esterházy, come Kapellmeister.',
    'Perché ha scritto musica sacra e opere?\n\nDa Kapellmeister era tenuto a comporre per le funzioni religiose di corte (messe, oratori) e per gli eventi privati della famiglia Esterházy.',
    'Qual è la sua opera più famosa?\n\nLa Creazione (1798), il suo capolavoro assoluto.',
    'Quante sinfonie ha composto?\n\n104.',
    'Cosa significa il nome "La Sorpresa"?\n\nL\'accordo improvviso nel 2° movimento, pensato per "svegliare" il pubblico distratto.',
    "MP3",
    'Chi sono stati i suoi allievi più celebri?\n\nBeethoven, che lo considerò un padre spirituale.',
    'Cosa ha in comune Haydn con Mozart?\n\nSi conoscevano e si stimavano a vicenda; Mozart gli dedicò un quartetto d\'archi.',
    'Perché la Sinfonia n. 45 si chiama "Il Congedo"?\n\nI musicisti escono uno a uno durante l\'ultimo movimento: era un "avviso" al principe che Haydn voleva andarsene.',
    'Quale tema musicale è diventato l\'inno imperiale austriaco?\n\nIl 2° movimento del Quartetto op. 76 n. 3, "L\'Imperatore".',
    'Perché si chiama "La Londinese"?\n\nPerché è l\'ultima delle 12 sinfonie composte durante il soggiorno a Londra (1791-1795).',
    'Che differenza c\'era tra la corte Esterházy e Londra?\n\nA Esterházy componeva per un solo padrone; a Londra scriveva per un pubblico vasto e per i concerti pubblici.',
    'In quale città è morto?\n\nVienna, nel 1809.',
    'Perché si dice che Haydn è il "padre" della sinfonia?\n\nPerché ne ha fissato la struttura in 4 movimenti e ne ha composto ben 104, dando forma definitiva al genere.',
]

@bot.message_handler(commands=['start'])
def benvenuto(message):
    chat_id = message.chat.id
    for msg in messaggi:
        if msg == "MP3":
            bot.send_audio(chat_id, "https://files.catbox.moe/yl85gw.mp3", title="Haydn - Sinfonia n. 100 'Militare'", performer="Franz Joseph Haydn")
        else:
            bot.send_message(chat_id, msg)
        time.sleep(2)

@bot.message_handler(func=lambda message: True)
def default(message):
    bot.send_message(message.chat.id, "Scrivi /start per iniziare.")

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")
    def log_message(self, format, *args):
        pass

def start_server():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), HealthHandler).serve_forever()

if __name__ == "__main__":
    threading.Thread(target=start_server, daemon=True).start()
    bot.infinity_polling()   

import telebot
import time
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

QA = [
    ("qual è il suo ruolo nella storia della musica", 'Sono considerato il "padre della sinfonia e del quartetto d\'archi".'),
    ("dove è nato e quando", 'Rohrau, Austria, nel 1732.'),
    ("dove ha lavorato per 30 anni", 'Al servizio della famiglia Esterházy, come Kapellmeister.'),
    ("perché ha scritto musica sacra e opere", 'Da Kapellmeister era tenuto a comporre per le funzioni religiose di corte (messe, oratori) e per gli eventi privati della famiglia Esterházy.'),
    ("qual è la sua opera più famosa", 'La Creazione (1798), il suo capolavoro assoluto.'),
    ("quante sinfonie ha composto", '104.'),
    ("cosa significa il nome la sorpresa", 'L\'accordo improvviso nel 2° movimento, pensato per "svegliare" il pubblico distratto.'),
    ("mi puoi suonare una sua sinfonia", "MP3"),
    ("chi sono stati i suoi allievi più celebri", 'Beethoven, che lo considerò un padre spirituale.'),
    ("cosa ha in comune haydn con mozart", 'Si conoscevano e si stimavano a vicenda; Mozart gli dedicò un quartetto d\'archi.'),
    ("perché la sinfonia n. 45 si chiama il congedo", 'I musicisti escono uno a uno durante l\'ultimo movimento: era un "avviso" al principe che Haydn voleva andarsene.'),
    ("quale tema musicale è diventato l'inno imperiale austriaco", 'Il 2° movimento del Quartetto op. 76 n. 3, "L\'Imperatore".'),
    ("perché si chiama la londinese", 'Perché è l\'ultima delle 12 sinfonie composte durante il soggiorno a Londra (1791-1795).'),
    ("che differenza c'era tra la corte esterházy e londra", 'A Esterházy componeva per un solo padrone; a Londra scriveva per un pubblico vasto e per i concerti pubblici.'),
    ("in quale città è morto", 'Vienna, nel 1809.'),
    ("perché si dice che haydn è il padre della sinfonia", 'Perché ne ha fissato la struttura in 4 movimenti e ne ha composto ben 104, dando forma definitiva al genere.'),
]

@bot.message_handler(commands=['start'])
def benvenuto(message):
    bot.send_message(message.chat.id, "Ciao! Scrivi una delle 16 domande e ti rispondo.\n\nEsempio: 'Dove è nato e quando?'")

@bot.message_handler(func=lambda message: message.text)
def rispondi(message):
    testo = message.text.lower().strip()
    for domanda, risposta in QA:
        if domanda in testo:
            if risposta == "MP3":
                bot.send_audio(message.chat.id, "https://files.catbox.moe/yl85gw.mp3", title="Haydn - Sinfonia n. 100 'Militare'", performer="Franz Joseph Haydn")
            else:
                bot.send_message(message.chat.id, risposta)
            return
    bot.send_message(message.chat.id, "Non ho capito. Scrivi /start per un promemoria.")

@bot.message_handler(func=lambda message: not message.text)
def non_testo(message):
    bot.send_message(message.chat.id, "Scrivi una domanda in testo. /start per un promemoria.")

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

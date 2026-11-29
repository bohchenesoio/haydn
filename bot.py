import telebot
import time
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

QA = {
    "ruolo": 'Sono considerato il "padre della sinfonia e del quartetto d\'archi".',
    "nato": 'Rohrau, Austria, nel 1732.',
    "lavorato": 'Al servizio della famiglia Esterházy, come Kapellmeister.',
    "sacra": 'Da Kapellmeister era tenuto a comporre per le funzioni religiose di corte (messe, oratori) e per gli eventi privati della famiglia Esterházy.',
    "famosa": 'La Creazione (1798), il suo capolavoro assoluto.',
    "sinfonie": '104.',
    "sorpresa": 'L\'accordo improvviso nel 2° movimento, pensato per "svegliare" il pubblico distratto.',
    "suona": "MP3",
    "allievi": 'Beethoven, che lo considerò un padre spirituale.',
    "mozart": 'Si conoscevano e si stimavano a vicenda; Mozart gli dedicò un quartetto d\'archi.',
    "congedo": 'I musicisti escono uno a uno durante l\'ultimo movimento: era un "avviso" al principe che Haydn voleva andarsene.',
    "inno": 'Il 2° movimento del Quartetto op. 76 n. 3, "L\'Imperatore".',
    "londinese": 'Perché è l\'ultima delle 12 sinfonie composte durante il soggiorno a Londra (1791-1795).',
    "differenza": 'A Esterházy componeva per un solo padrone; a Londra scriveva per un pubblico vasto e per i concerti pubblici.',
    "morto": 'Vienna, nel 1809.',
    "padre": 'Perché ne ha fissato la struttura in 4 movimenti e ne ha composto ben 104, dando forma definitiva al genere.',
}

@bot.message_handler(commands=['start'])
def benvenuto(message):
    bot.send_message(message.chat.id, "Ciao! Scrivi una parola chiave e ti rispondo.\n\nEsempi: ruolo, nato, sinfonie, sorpresa, allievi, mozart, congedo, inno, londinese, differenza, morto, padre, suona")

@bot.message_handler(func=lambda message: message.text)
def rispondi(message):
    testo = message.text.lower().strip()
    for key, risposta in QA.items():
        if key in testo:
            if risposta == "MP3":
                bot.send_audio(message.chat.id, "https://files.catbox.moe/yl85gw.mp3", title="Haydn - Sinfonia n. 100 'Militare'", performer="Franz Joseph Haydn")
            else:
                bot.send_message(message.chat.id, risposta)
            return
    bot.send_message(message.chat.id, "Non ho capito. Scrivi /start per vedere le parole chiave.")

@bot.message_handler(func=lambda message: not message.text)
def non_testo(message):
    bot.send_message(message.chat.id, "Scrivi una parola chiave in testo. /start per l'elenco.")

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

import os
import re
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

QA = [
    (
        "qual è il mio ruolo nella storia della musica",
        'Sono considerato il "padre della sinfonia e del quartetto d\'archi".',
    ),
    (
        "dove sono nato e quando",
        "Sono nato a Rohrau, in Austria, nel 1732.",
    ),
    (
        "dove ho lavorato per 30 anni",
        "Ho lavorato per 30 anni al servizio della famiglia Esterházy come Kapellmeister.",
    ),
    (
        "perché ho scritto musica sacra e opere",
        "Da Kapellmeister ero tenuto a comporre per le funzioni religiose di corte (messe, oratori) e per gli eventi privati della famiglia Esterházy.",
    ),
    (
        "qual è la mia opera più famosa",
        "La mia opera più famosa è La Creazione (1798), che considero il mio capolavoro assoluto.",
    ),
    (
        "quante sinfonie ho composto",
        "Ho composto 104 sinfonie.",
    ),
    (
        "cosa significa il nome la sorpresa",
        'Significa l\'accordo improvviso nel 2° movimento, che ho pensato per "svegliare" il pubblico distratto.',
    ),
    (
        "mi puoi suonare una mia sinfonia",
        "MP3",
    ),
    (
        "chi sono stati i miei allievi più celebri",
        "Tra i miei allievi più celebri c'è Beethoven, che mi ha considerato un padre spirituale.",
    ),
    (
        "cosa ho in comune con mozart",
        "Io e Mozart ci conoscevamo e ci stimavamo a vicenda; lui mi ha anche dedicato un quartetto d'archi.",
    ),
    (
        "perché la sinfonia n 45 si chiama il congedo",
        'I miei musicisti escono uno a uno durante l\'ultimo movimento: era un "avviso" al principe che volevo andarmene.',
    ),
    (
        "quale tema musicale mio è diventato l'inno imperiale austriaco",
        'È il 2° movimento del mio Quartetto op. 76 n. 3, "L\'Imperatore".',
    ),
    (
        "perché si chiama la londinese",
        "Si chiama così perché è l'ultima delle 12 sinfonie che ho composto durante il mio soggiorno a Londra (1791-1795).",
    ),
    (
        "che differenza c'era tra la corte esterházy e londra",
        "Alla corte Esterházy componevo per un solo padrone, mentre a Londra scrivevo per un pubblico vasto e per i concerti pubblici.",
    ),
    (
        "in quale città sono morto",
        "Sono morto a Vienna nel 1809.",
    ),
    (
        "perché si dice che sono il padre della sinfonia",
        "Si dice così perché ho fissato la struttura in 4 movimenti e ho composto ben 104 sinfonie, dando forma definitiva al genere.",
    ),
]

DOMANDE = [
    "1. Qual è il mio ruolo nella storia della musica?",
    "2. Dove sono nato e quando?",
    "3. Dove ho lavorato per 30 anni?",
    "4. Perché ho scritto musica sacra e opere?",
    "5. Qual è la mia opera più famosa?",
    "6. Quante sinfonie ho composto?",
    "7. Cosa significa il nome \"La Sorpresa\"?",
    "8. Mi puoi suonare una mia sinfonia?",
    "9. Chi sono stati i miei allievi più celebri?",
    "10. Cosa ho in comune con Mozart?",
    "11. Perché la Sinfonia n. 45 si chiama \"Il Congedo\"?",
    "12. Quale tema musicale mio è diventato l'inno imperiale austriaco?",
    "13. Perché si chiama \"La Londinese\"?",
    "14. Che differenza c'era tra la corte Esterházy e Londra?",
    "15. In quale città sono morto?",
    "16. Perché si dice che sono il \"padre\" della sinfonia?",
]


def normalizza_testo(testo):
    testo = testo.lower()
    testo = (
        testo.replace('"', "")
        .replace("'", "")
        .replace("’", "")
        .replace("«", "")
        .replace("»", "")
    )
    testo = re.sub(r"[^\w\sàèéìòù]", " ", testo)
    testo = re.sub(r"\s+", " ", testo).strip()
    return testo


def invia_audio_sinfonia(chat_id):
    url_mp3 = "https://files.catbox.moe/yl85gw.mp3"
    bot.send_chat_action(chat_id, "upload_audio")

    try:
        bot.send_audio(
            chat_id,
            url_mp3,
            title="Haydn - Sinfonia n. 100 'Militare'",
            performer="Franz Joseph Haydn",
        )
        return
    except Exception as e1:
        print(f"Errore send_audio diretto: {e1}", flush=True)

    try:
        req = urllib.request.Request(
            url_mp3,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=25) as resp:
            audio_bytes = resp.read()

        bot.send_audio(
            chat_id,
            audio_bytes,
            title="Haydn - Sinfonia n. 100 'Militare'",
            performer="Franz Joseph Haydn",
        )
    except Exception as e2:
        print(f"Errore invio audio tramite bytes: {e2}", flush=True)
        bot.send_message(
            chat_id,
            f"Non sono riuscito a inviarti l'audio in questo momento. Puoi ascoltarlo qui: {url_mp3}",
        )


@bot.message_handler(commands=["start"])
def benvenuto(message):
    testo = "Ciao, sono Franz Joseph Haydn! Scrivimi una di queste domande:\n\n"
    for d in DOMANDE:
        testo += d + "\n"
    bot.send_message(message.chat.id, testo)


@bot.message_handler(func=lambda message: message.text)
def rispondi(message):
    testo = normalizza_testo(message.text)
    for domanda, risposta in QA:
        if normalizza_testo(domanda) in testo:
            if risposta == "MP3":
                invia_audio_sinfonia(message.chat.id)
            else:
                bot.send_message(message.chat.id, risposta)
            return
    bot.send_message(
        message.chat.id,
        "Non ho capito. Scrivi /start per rivedere le mie domande.",
    )


@bot.message_handler(func=lambda message: not message.text)
def non_testo(message):
    bot.send_message(
        message.chat.id,
        "Scrivimi una domanda in testo. Usa /start per rivedere le mie domande.",
    )


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, format, *args):
        pass


def start_server():
    port = int(os.environ.get("PORT", 10000))
    print(f"Avvio server HTTP sulla porta {port}", flush=True)
    HTTPServer(("0.0.0.0", port), HealthHandler).serve_forever()


if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("Variabile d'ambiente BOT_TOKEN mancante!")

    try:
        bot.remove_webhook()
    except Exception as e:
        print(f"Avviso remove_webhook: {e}", flush=True)

    threading.Thread(target=start_server, daemon=True).start()
    print("Bot avviato e in ascolto...", flush=True)

    while True:
        try:
            bot.infinity_polling(
                timeout=20,
                long_polling_timeout=15,
                skip_pending=False,
            )
        except Exception as e:
            attesa = 10 if "409" in str(e) else 5
            print(f"Errore polling ({e}), riprovo tra {attesa}s", flush=True)
            time.sleep(attesa)

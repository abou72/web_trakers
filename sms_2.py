import requests
from bs4 import BeautifulSoup
import time

#URL = "https://www.sikafinance.com/actualites"

URL = "https://www.financialafrik.com/"
#URL = "https://www.sikafinance.com/"



KEYWORDS = ["nommé", "directeur", "dg", "pca", "président"," trump","iran"]

# fichier pour stocker les articles déjà vus
SEEN_FILE = "changement_important.txt"

def load_seen():
    try:
        with open(SEEN_FILE, "r") as f:
            return set(f.read().splitlines())
    except:
        return set()

def save_seen(seen):
    with open(SEEN_FILE, "w") as f:
        for link in seen:
            f.write(link + "\n")

def check_news():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.find_all("a")

    seen = load_seen()
    new_seen = set(seen)

    for a in articles:
        title = a.get_text().lower()
        link = a.get("href")

        if not link or not title:
            continue

        # vérifier mots-clés
        if any(keyword in title for keyword in KEYWORDS):
            full_link = "https://www.financialafrik.com/" + link

            if full_link not in seen:
                print("🆕 Nouvelle info détectée !")
                print(title)
                print(full_link)
                print("-" * 50)

                # 👉 ici tu peux ajouter envoi email ou notif
                new_seen.add(full_link)

    save_seen(new_seen)

# boucle (vérifie toutes les 10 minutes)
while True:
    print("🔍 Vérification des actualités...")
    check_news()
    time.sleep(600)
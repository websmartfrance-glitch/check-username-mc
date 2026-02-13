import requests
import time

input_file = "pseudo.txt"
output_file = "valid.txt"

def check_name(name):
    url = f"https://api.mojang.com/users/profiles/minecraft/{name}"
    r = requests.get(url)

    if r.status_code == 404:
        return True  # disponible
    elif r.status_code == 200:
        return False  # pris
    else:
        return None  # erreur API

with open(input_file, "r", encoding="utf-8") as f:
    pseudos = [line.strip() for line in f if line.strip()]

# ouvre en append pour sauvegarder au fur et à mesure
with open(output_file, "a", encoding="utf-8") as valid_file:
    for pseudo in pseudos:
        result = check_name(pseudo)

        if result is True:
            print(f"{pseudo} -> DISPONIBLE")
            valid_file.write(pseudo + "\n")
            valid_file.flush()  # écrit immédiatement dans le fichier
        elif result is False:
            print(f"{pseudo} -> PRIS")
        else:
            print(f"{pseudo} -> ERREUR API")

        time.sleep(0.6)  # évite le rate limit Mojang

print("Check terminé.")

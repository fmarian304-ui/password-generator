import random
import string

def generare_parola(lungime=12, include_numere=True, include_simboluri=True):
    litere_mari = string.ascii_uppercase
    litere_mici = string.ascii_lowercase
    cifre = string.digits
    simboluri = "!@#$%^&*()-_=+?/"

    caractere = litere_mari + litere_mici

    if include_numere:
        caractere += cifre
    if include_simboluri:
        caractere += simboluri

    parola = "".join(random.choice(caractere) for _ in range(lungime))
    return parola

def main():
    print("=== Generator de parole ===")

    try:
        lungime = int(input("Alege lungimea parolei (ex: 12): "))
    except ValueError:
        print("Trebuie să introduci un număr!")
        return

    include_numere = input("Include numere? (da/nu): ").lower() == "da"
    include_simboluri = input("Include simboluri? (da/nu): ").lower() == "da"

    parola = generare_parola(lungime, include_numere, include_simboluri)
    print("\nParola generată este:")
    print("--------------------------------")
    print(parola)
    print("--------------------------------")

if __name__ == "__main__":
    main()

# Versiunea 2:
# in versiunea asta fiecare caiet va fi un obiect, si clasa caiet va avea metoda de adaugare text, si verificare daca
# daca in care se scrie in caiet este sau nu setata. Si voi mai avea o clasa care va avea lista de caiete. Si se va chema
# Biblioteca, si biblioteca va avea niste metode de unde pot vedea lista te de caiete, si poti sa vizualizezi continutul
# unui caiet, daca doresti.

from py_compile import main
import sys
from datetime import datetime

class Caiet:
    def __init__(self, fisier_titlu="titluri.txt"):
        self.fisier_titlu = fisier_titlu
        open(self.fisier_titlu, "a").close() #creez fisierul daca nu exista deja

    def adauga_continut(self, nume_caiet, continut):
        data = 0
        data_curenta = datetime.now().strftime("%d/%m/%Y") #data curenta, pentru a fi adaugata in caiet daca nu exista deja
        with open(nume_caiet, "r") as fisier_caiet:
            for linie in fisier_caiet:
                if(linie.strip() == data_curenta):
                    data = 1
                    break
                else:
                    data = 2
        with open(nume_caiet, "a") as fisier_caiet:
            if(data == 2 or data == 0):
                fisier_caiet.write(data_curenta + "\n")
            fisier_caiet.write(continut + "\n")
    
class Biblioteca:
    def __init__(self):
        self.lista_caiete = []

    def __str__(self):
        return "\n".join([caiet.fisier_titlu for caiet in self.lista_caiete])

    def adauga_caiet(self, nume_caiet):
        caiet = Caiet(nume_caiet)
        self.lista_caiete.append(caiet)

    def afiseaza_lista_caiete(self):
        print("Lista de caiete:")
        for caiet in self.lista_caiete:
            print(caiet)

    def adauga_continut(self, nume_caiet, continut):
        for caiet in self.lista_caiete:
            if caiet.fisier_titlu == nume_caiet:
                caiet.adauga_continut(nume_caiet, continut)
                break

def setup(biblioteca):
    with open("titluri.txt", "r") as fisier_titluri:
        for linie in fisier_titluri:
            nume_caiet = linie.strip()
            biblioteca.adauga_caiet(nume_caiet)

def close(biblioteca):
    with open("titluri.txt", "w") as fisier_titluri:
        for caiet in biblioteca.lista_caiete:
            fisier_titluri.write(caiet.fisier_titlu + "\n")

def main():
    biblioteca = Biblioteca()
    setup(biblioteca)
    caiet = sys.argv[1].strip().lower() #facem ca oricum se va scrie numele caietului, sa nu fie case sensitive
    nume_fisier = caiet + ".txt"

    if(caiet.lower() == "caiete"):
        print(biblioteca)
    else:
        biblioteca.adauga_caiet(nume_fisier) #adaugam caietul in biblioteca
        continut = input("Introduceti textul dorit: ")
        biblioteca.adauga_continut(nume_fisier, continut) #adaugam data curenta in caiet daca nu exista deja
    close(biblioteca)

main()
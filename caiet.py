# Versiunea 1:
# deci acest proiect este despre un caiet de notite, unde se introduce direct din terminal numele caietului de notite in care se doreste sa se scrie cand se ruleaza numele programului
# si dupa aceea se va scrie textul dorit, daca in ziua in care se noteaza in caiet este prima data cand se noteaza, implicit se adauga data curenta in caiet, ca si titlu. Daca caietul nu a 
# mai fost folosit, se va creea un fisier nou, cu numele lui.

import sys
from datetime import datetime


list = [] #lista caietelor
caiet = sys.argv[1].strip().lower() #facem ca oricum se va scrie numele caietului, sa nu fie case sensitive
ok = 0
data = 0
nume_fisier = caiet + ".txt"
data_curenta = datetime.now().strftime("%d/%m/%Y") #data curenta, pentru a fi adaugata in caiet daca nu exista deja

#momentan lucrez doar cu fisierul de meniu al caietelor
with  open("titluri.txt", "a+") as fisier_titlu:
    #fisier cu titlurile caietelor, aici fac toata procesarea continutului
    fisier_titlu.seek(0) #ne mutam la inceputul fisierului pentru a citi continutul
    for titlu in fisier_titlu:
        if(titlu.strip() == nume_fisier):
            ok = 1
            break
    if ok == 0:
        print("Caietul nu exista inca, se va creea")
        fisier_titlu.write(caiet + ".txt\n")
        open(nume_fisier, "w").close() #creez fisierul caietului
    else:
        print("Caietul a fost gasit in lista!")

continut = input("Introduceti textul dorit: ")

with open(nume_fisier, "r") as fisier_caiet:
                for linie in fisier_caiet:
                    if(linie.strip() == data_curenta):
                        data = 1
                        break
                    else:
                        data = 2
print(data)

with open(nume_fisier, "a") as fisier_caiet:
    if(data == 2 or data == 0):
        fisier_caiet.write(data_curenta + "\n")
    fisier_caiet.write(continut + "\n")
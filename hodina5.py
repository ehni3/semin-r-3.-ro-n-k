#Vytvor funkciu vitaj(), ktorá vypíše 3 ľubovoľné vety. Zavolaj ju dvakrát.
def vitaj():
    print("Vitaj.")
    print("Ako sa máš?")
    print("Ako sa voláš?")
vitaj()
vitaj()

#Vytvor funkciu pozdrav(priezvisko), ktorá pozdraví používateľa podľa mena
def pozdrav(priezvisko):
    priezvisko=input("Zadaj svoje priezvisko: ")
    print("Ahoj ",priezvisko)
pozdrav("priezvisko")

#Vytvor funkciu sucin(a,b), ktorá vypíše súčin dvoch čísel
def sucin():
    a=int(input("Zadaj číslo: "))
    b=int(input("Zadaj čislo: "))
    sucin=a*b
    print(sucin)
sucin()

#Vytvor funkciu obvod(a,b),ktorá vypočíta a vypíše obvod obdĺžnika
def obvod():
    a=int(input("Zadaj číslo: "))
    b=int(input("Zadaj čislo: "))
    obvod=a*b
    print(obvod)
obvod()

#Vytvor funkciu parnost (cislo), ktorá určí, či je číslo párne alebo nepárne.
def parnost(cislo):
    cislo=int(input("Zadaj číslo: "))
    if cislo %2 == 0:
        print("Číslo je párne.")
    else:
        print("Číslo je nepárne.")
parnost("cislo")

#RETURN

#Vytvor funkciu sucet(a, b), ktorá vráti súčet dvoch čísel. Výsledok následne vynásob tromi.
def sucet(a, b):
    return (a + b) * 3
a = 8
b = 9
vysledok = sucet(a, b)
print(vysledok)

#Vytvor funkciu obsah(a, b), ktorá vráti obsah obdĺžnika. Vypočítaj a porovnaj obsah dvoch obdĺžnikov.

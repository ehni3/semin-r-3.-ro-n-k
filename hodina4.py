def priemer(znamky:(_len_)):
     vysledok=sum(znamky)/len(znamky)
ziak_1=[1,2,4,2,5]
ziak_2=[1,3,1,1,2,5]
ziak_3=[1,2,4,1,5]
ziak_4=[1,4,1,1,3,5]
print(priemer(ziak_1))

def vypis(): #bez parametra
    print("***********")
    print("***************")
    print("I love python")
    print("***************")
    print("***********")
vypis()

def pozdrav():
    print("ahoj fero")
    print("ako sa máš")
pozdrav()

def nazov():
    meno=str(input("Zadaj meno: "))
    print("Ako sa voláš ", meno)
    print("Ahoj ", meno)

nazov()

#vytvor vlastnú funkciu aby načítala parametre od používatela (číslo)
def cisla():
    cislo=int(input("Zadaj cislo: "))
    print(cislo)
cisla()
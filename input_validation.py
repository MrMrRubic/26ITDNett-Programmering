# Handlekurv
# Brukeren oppgir et budsjett og legger varer i handlekurven.
# Programmet stopper når brukeren skriver 'ferdig', og skriver ut en kvittering.


### FUNKSJONER ###
# Alle funksjoner skal stå øverst i programmet. Skriv de her. #
def les_heltall(ledetekst, minimum, maksimum):
    while True:
        try:
            heltall = int(input(ledetekst))
        except ValueError:
            print("Verdien må være et heltall")
            continue
        if heltall > maksimum:
            print("tallet må være maks ", maksimum)
        elif heltall < minimum:
            print("Tallet må være minst ", minimum)
        else:
            return heltall


def les_desimaltall(ledetekst, minimum, maksimum):
    while True:
        try:
            desimaltall = int(input(ledetekst))
        except ValueError:
            print("Verdien må være et heltall")
            continue
        if desimaltall > maksimum:
            print("tallet må være maks ", maksimum)
        elif desimaltall < minimum:
            print("Tallet må være minst ", minimum)
        else:
            return heltall


### Resten av programmet ###

totalt = 0
handlekurv = []

# Hent budsjett
budsjett = float(input("Hva er ditt budsjett? "))

# Legg til varer helt til brukeren skriver 'ferdig'
while True:
    vare = input("Varenavn ('ferdig' for å avslutte): ")
    if vare == "ferdig":
        break # Vi går ut av while løkke uten å skrive noe til handlekurv.

    les_heltall("Hva er prisen på varen? ",1.0,budsjett)

    les_desimaltall("Hvor mange kjøpte du? ",1,9999)

    # Sjekk om varen får plass innenfor budsjettet
    ny_total = totalt + (pris * ant)
    if ny_total > budsjett:
        print("Pris overstiger budsjett. Prøv ny vare")
        continue # Vi starter While løkke på nytt, og ber om ny vare

    # Varen får plass: legg den i handlekurven
    handlekurv.append((vare, pris, ant)) # Legger til vare, pris og antall til handlekurv som en tuple. handlekurv = [(vare1, pris1, ant1), (vare2, pris2, ant2)]
    totalt = ny_total
    print("Total så langt:", totalt)
    print("Gjenværende budsjett:", budsjett - totalt)
print()

# Skriv ut kvittering
if len(handlekurv) == 0:
    print("Ingen varer i handlekurven")
else:
    print("###", "-" * 10, "KVITTERING", "-" * 10, "###", end="\n\n") # Skriver ut Kvittering overskrift.
    i = 1
    for varenavn, varepris, vareantall in handlekurv:
        print(i, "|", varenavn, vareantall, "x", varepris, "kr =", varepris * vareantall, "kr")
        i += 1
    print()
    print("###", "-" * 12, "TOTALT", "-" * 12, "###", end="\n\n") # Skriver ut Totalt overskrift
    # Rabatt: 10 % hvis totalen er minst 500 kr og det er mer enn 2 varer
    if totalt >= 500 and len(handlekurv) > 2:
        print("Rabatt (10 %):", totalt * 0.1, "kr")
        print("Å betale:", totalt * 0.9, "kr")
    else:
        print("Å betale:", totalt, "kr")
print() # Tom print til slutt. Kun for visuelt
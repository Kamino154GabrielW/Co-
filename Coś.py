def pokaz_zadania():
    if not lista_zadan:
        print("Brak zadań w planerze.")
    else:
        for i, zadanie in enumerate(lista_zadan, 1):
            print(f"{i}. {zadanie}")

def dodaj_zadanie():
    zadanie = input("Dodaj zadanie do planera: ")
    lista_zadan.append(zadanie)

def usun_zadanie():
    pokaz_zadania()
    numer = int(input("Podaj numer zadania do usunięcia: "))
    if 1 <= numer <= len(lista_zadan):
        lista_zadan.pop(numer-1)

# proste menu
while True:
    print("\n1. Pokaż zadania\n2. Dodaj zadanie\n3. Usuń zadanie\n4. Wyjdź")
    wybor = input("Wybierz opcję: ")
    if wybor == "1": pokaz_zadania()
    elif wybor == "2": dodaj_zadanie()
    elif wybor == "3": usun_zadanie()
    elif wybor == "4": break

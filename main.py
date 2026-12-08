while True:

    print("\n--- KALKULATOR ---")

    print("1 - Dodawanie")

    print("2 - Odejmowanie")

    print("3 - Mnożenie")

    print("4 - Dzielenie")

    print("0 - Zakończ program")



    wybor = input("Podaj opcję: ")



    if wybor == "0":

        print("Dziękuję za skorzystanie z kalkulatora. Do widzenia!")

        break



    elif wybor in ("1", "2", "3", "4"):

        a = float(input("Podaj pierwszą liczbę: "))

        b = float(input("Podaj drugą liczbę: "))



        if wybor == "1":

            print("Wynik:", a + b)

        elif wybor == "2":

            print("Wynik:", a - b)

        elif wybor == "3":

            print("Wynik:", a * b)

        elif wybor == "4":

            if b == 0:

                print("Nie można dzielić przez zero!")

            else:

                print("Wynik:", a / b)



    else:

        print("Nieznana opcja! Wybierz od 0 do 4.")
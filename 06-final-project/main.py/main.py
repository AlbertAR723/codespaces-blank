print("=== KALKULATOR ===")

while True:
        print("\n1. Dodaj")
        print("2. Odejmij")
        print("3. Pomnóż")
        print("4. Podziel")
        print("0. Zakończ")

        wybor = input("Wybierz opcję: ")

        if wybor == "0":
               print("Zakończono program.")
               break

        if wybor in ("1", "2", "3", "4"):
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
                           print("Nie można dzielić przez            zero!")
                     else:
                           print("Wynik:", a / b)
        else:
            print("Nieznana opcja! Wybierz od 0 do 4.")

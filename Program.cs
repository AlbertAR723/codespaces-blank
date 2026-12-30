using System;
using System.Collections.Generic;

class Program
{
    static void Main(string[] args)
    {
        List<string> cars = new List<string>
        {
            "BMW 320d",
            "Audi A4",
            "Mercedes C200",
            "Toyota Corolla"
        };

        List<string> rentedCars = new List<string>();

        while (true)
        {
            Console.Clear();
            Console.WriteLine("==============================");
            Console.WriteLine("       CAR RENTAL SYSTEM");
            Console.WriteLine("==============================");
            Console.WriteLine("1. Show available cars");
            Console.WriteLine("2. Rent a car");
            Console.WriteLine("3. Return a car");
            Console.WriteLine("4. Exit");
            Console.WriteLine();
            Console.Write("Choose an option: ");

            string choice = Console.ReadLine() ?? "";

            if (choice == "1")
            {
                Console.WriteLine("\nAvailable cars:");

                foreach (string car in cars)
                    Console.WriteLine("- " + car);
            }
            else if (choice == "2")
            {
                Console.Write("Enter car name: ");
                string car = Console.ReadLine() ?? ""; 

                if (cars.Remove(car))
                {
                    rentedCars.Add(car);
                    Console.WriteLine("Car rented successfully!");
                }
                else
                    Console.WriteLine("Car is not available.");
            }
            else if (choice == "3")
            {
                Console.Write("Enter car name: ");
                string car = Console.ReadLine() ?? "";

                if (rentedCars.Remove(car))
                {
                    cars.Add(car);
                    Console.WriteLine("Car returned successfully!");
                }
                else
                    Console.WriteLine("This car was not rented.");
            }
            else if (choice == "4")
            {
                Console.WriteLine("Goodbye!");
                break;
            }
            else
                Console.WriteLine("Invalid option!");

            Console.WriteLine("\nPress Enter to continue...");

            Console.ReadLine();
        }
    }
}


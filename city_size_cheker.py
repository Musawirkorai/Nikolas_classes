london_population = 9000000
temp_of_london = 12

city = input("Enter the city name to compare with london: ")
population = float(input(f"Enter the Population of {city}: "))
temperature = float(input(f"Enter the Temperature of {city}: "))

if population > london_population and temperature > temp_of_london:
    print(f"{city} : is Bigger than London.......")
    print(f"{city} is hotter than London")

elif population < london_population and temperature < temp_of_london:
    print(f"{city} : is Smaller than London.....")
    print(f"{city} is Colder than London")

else:
    print(f"{city} has different characteristics compared to London......")









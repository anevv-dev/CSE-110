
year_input = int(input("Enter a year: "))

year_total = 0
year_count = 0

min_year_life = float("inf")
min_year_country = ""

max_year_life = -1
max_year_country = ""

with open("life-expectancy.csv") as data_file:
    next(data_file)

    for line in data_file:
        line = line.strip()
        parts = line.split(",")

        country = parts[0]
        code = parts[1]
        year = int(parts[2])
        life_expectancy = float(parts[3])

        if year == year_input:
            year_total += life_expectancy
            year_count += 1

            if life_expectancy < min_year_life:
                min_year_life = life_expectancy
                min_year_country = country

            if life_expectancy > max_year_life:
                max_year_life = life_expectancy
                max_year_country = country

if year_count != 0:
    average_for_year = year_total / year_count

    print(f"\nFor year {year_input}:")
    print(f"The average life expectancy across all countries was: {average_for_year:.2f}")
    print(f"The min life expectancy was in: {min_year_country} with {min_year_life}")
    print(f"The max life expectancy was in: {max_year_country} with {max_year_life}")
else:
    print("No data for that year.")

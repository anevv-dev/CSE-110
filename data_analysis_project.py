min_life = 9999
min_country = ""
min_year = ""

highest_life = -1
highest_country = ""
highest_year = ""

year_input = input("Enter a year: ")

year_total = 0
year_count = 0
min_year_life = ""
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

        # if life_expectancy < min_life:
        #     min_life = life_expectancy
        #     min_country = country
        #     min_year = year

        # elif life_expectancy > highest_life:
        #     highest_life = life_expectancy
        #     highest_country = country
        #     highest_year = year

        if year == year_input:
            year_total += life_expectancy
            year_count += 1

        if life_expectancy != min_year_life:
            min_year_life = life_expectancy
            min_year_country = country


# print(f"The overall min life expectancy is: {min_life} from {min_country} in {min_year}")
# print(f"The overall highest life expectancy is: {highest_life} from {highest_country} in {highest_year}")

    if year_count != 0:
        average_for_year = year_total / year_count
        print(f"\nFor year {year_input}:")
        print(f"The average life expectancy across all countries was: {average_for_year:.2f}")
        print(f"The min life expectancy was in: {min_country} with {min_life}")
        print(f"The max life expectancy was in: {highest_country} from {highest_life}")
    else:
        print("No data for that year.")

        # elif life_expectancy > min_life:
        #     print(f"The overall max life expectancy is {life_expectancy} from {entity} in {year}")

# 61.49 from Zimbabwe in 2019

    #Entity,Code,Year,Life expectancy (years)
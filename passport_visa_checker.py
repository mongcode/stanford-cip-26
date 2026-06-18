from ai import call_gpt

"""
User checking which countries they are free visa-ing based on The Passport Index data (www.thepassportindex.org)
"""

def main():
    print("✈️WELCOME TO PASSPORT VISA CHECKER🌍")
    print("==========================") # 26 = to represent CIP26 :)

    again = "yes"
    while again in ("yes", "y"):
        passport = input("What passport do you have? ")
        print()

        print("What do you want to check?")
        print("  1. Visa-free countries")
        print("  2. Countries that require a visa")
        print("  3. Check a specific country")
        print()

        choice = input("Enter 1, 2, or 3: ")

        print()

        if choice == "1":
            print("Let me check the embassies all over the world 🌏")
            result = get_visa_free_countries(passport)
            print_header(passport)
            print("Visa-free countries:")
            print(result)

        elif choice == "2":
            print("Let me check the embassies all over the world 🌏")
            result = get_visa_required_countries(passport)
            print_header(passport)
            print("Countries that require a visa:")
            print(result)

        elif choice == "3":
            print("Let me check the embassy of uhh...")
            print()
            country = input("Which country do you want to check? ")
            print()
            print(f"Let me check the embassy of {country}")
            result = check_specific_country(passport, country)
            print_header(passport)
            print(f"Visa requirement to visit {country}:")
            print(result)

        else:
            print("Invalid choice. Please run the program again and enter 1, 2, or 3")

        print()
        print("--------------------------") # 26 dashes represents Code in Place 2026, the year I joined :)
        print("Data based on The Passport Index (thepassportindex.org)")

        print()
        again = input("Check another passport? (yes/no): ")
        if again not in ("yes", "y"):
            print()
            print("Safe travels! :)")
            print()


def get_visa_free_countries(passport):
    return call_gpt(
        f"List only the visa-free countries for a {passport} passport holder. "
        f"based on The Passport Index (thepassportindex.org). "
        f"Return only a comma-separated list of country names, nothing else. "
        f"Make the list in alphabetical order. "
    )


def get_visa_required_countries(passport):
    return call_gpt(
        f"List only the countries that require a visa for a {passport} passport holder. "
        f"based on The Passport Index (thepassportindex.org). "
        f"Return only a comma-separated list of country names, nothing else. "
        f"Make the list in alphabetical order. "
    )


def check_specific_country(passport, country):
    return call_gpt(
        f"What is the visa requirement for a {passport} passport holder visiting {country}?. "
        f"Based on The Passport Index (thepassportindex.org). "
        f"Be specific: state if it's visa-free (and for how many days), visa on arrival, e-visa, or requires a visa. "
        f"Keep the answer to 1-2 sentences. "
    )


def print_header(passport):
    print()
    print(f"Your passport: {passport}")
    print("--------------------------")

"""
The output should be something like
Your passport: Indonesia

Visa-free countries:
Malaysia, Singapore, Thailand, Turkey (etc)

You need visa for:
United States, Zimbabwe (etc)
"""

if __name__ == "__main__":
    main()
# Simple Calendar/Day Finder - Python Console Version

import datetime


def is_leap_year(year):
    """Check if a given year is a leap year."""
    # Leap year rule: divisible by 4, but not by 100, unless also divisible by 400
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False


def find_day(day, month, year):
    """Find the day of the week for a given date."""
    try:
        date_obj = datetime.date(year, month, day)
        day_name = date_obj.strftime("%A")  # Full weekday name, e.g. "Monday"
        return day_name
    except ValueError:
        return None


def get_days_in_month(month, year):
    """Return number of days in a given month, accounting for leap years."""
    days_in_months = {
        1: 31, 2: 29 if is_leap_year(year) else 28, 3: 31, 4: 30,
        5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31
    }
    return days_in_months.get(month, 0)


def show_month_info(month, year):
    """Show basic info about the month - useful before checking a date."""
    days = get_days_in_month(month, year)
    print(f"\n{year} - Month {month} has {days} days.")
    if month == 2:
        leap_status = "leap year" if is_leap_year(year) else "not a leap year"
        print(f"{year} is a {leap_status}.")


def main():
    print("=" * 45)
    print("        SIMPLE CALENDAR / DAY FINDER")
    print("=" * 45)

    while True:
        print("\n1. Find Day of the Week for a Date")
        print("2. Check if a Year is a Leap Year")
        print("3. Exit")

        choice = input("\nChoose an option (1-3): ").strip()

        if choice == "1":
            try:
                day = int(input("Enter day (1-31): "))
                month = int(input("Enter month (1-12): "))
                year = int(input("Enter year (e.g. 2026): "))

                show_month_info(month, year)

                day_name = find_day(day, month, year)

                if day_name:
                    print(f"\n{day:02d}/{month:02d}/{year} falls on a {day_name}.\n")
                else:
                    print("\nInvalid date entered. Please check day/month/year values.\n")

            except ValueError:
                print("\nInvalid input. Please enter numeric values only.\n")

        elif choice == "2":
            try:
                year = int(input("Enter year to check: "))
                if is_leap_year(year):
                    print(f"\n{year} is a LEAP year.\n")
                else:
                    print(f"\n{year} is NOT a leap year.\n")
            except ValueError:
                print("\nInvalid input. Please enter a valid year.\n")

        elif choice == "3":
            print("\nExiting Calendar/Day Finder. Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, or 3.\n")


# Run the program
if __name__ == "__main__":
    main()
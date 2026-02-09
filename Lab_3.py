# Function 1: Check if the given number is a proper day number and return "It is a Weekday!" if it is, or "It is a Weekend!" if it is not.
def check_weekday_or_weekend(day_number):
    if day_number < 1 or day_number > 7:
        return "Not a proper day number!"
    elif 1 <= day_number <= 5:
        return "It is a Weekday!"
    else:
        return "It is a Weekend!"

# Function 2: Check if the given number is a proper day number and return the corresponding day name.
def get_day_name(day_number):
    if day_number == 1:
        return "It is Monday!"
    elif day_number == 2:
        return "It is Tuesday!"
    elif day_number == 3:
        return "It is Wednesday!"
    elif day_number == 4:
        return "It is Thursday!"
    elif day_number == 5:
        return "It is Friday!"
    elif day_number == 6:
        return "It is Saturday!"
    elif day_number == 7:
        return "It is Sunday!"
    else:
        return "Not a proper day number!"

if __name__ == '__main__':
    day_number = int(input("Enter a day number: "))
    print(check_weekday_or_weekend(day_number))
    print(get_day_name(day_number))
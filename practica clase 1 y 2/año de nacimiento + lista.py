#Greeting the user and calculating the year of birth based on age and month
name = input("Hello, what's your name? ")
print(f"Hello {name}, welcome to the year of birth calculator!")

age = input(f"{name}, what's your age? ")
year = 2025 - int(age)
month = int(input("What month were you born in? (1-12) "))
if month > 12 or month < 1:
    print("Invalid month. Please enter a number between 1 and 12.")
else:
    month = (month)

    if month >= 7:
       year = (year - 1)
    else:
        year = (year)


print(f"you were born in: {year}. ")


list = [
        "doing hiking",
        "killing people",
        "playing sports",
        "staring at the ceiling",
        "reading books",
        "watching movies",
        ] 

sub_list = list[0::2]

list = input(f"what are the activities you are into? {sub_list} ")

if list in sub_list:
    print(f"Great! {name}, it's lovely that you enjoy {list}.")
else:
    print(f"That's interesting, {name}. It seems you like {list}, which is not in the suggested activities.")
# Asking the user about their favorite activity
favorite_activity = input(f"{name}, what is your favorite activity? ")
print(f"Wow, {name}, {favorite_activity} sounds like a lot of fun!")

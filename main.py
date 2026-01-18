book = input("Hello, would you like to book an appointment? ")
if book == "yes":
    time = input("Great, would you like it in the morning or evening?")
    if time == "morning":
        print("Morning appointment booked.")
    elif time == "evening":
        print("Evening appointment booked.")
    else:
        print("This input is invalid, check if you have mispelt anything.")
elif book == "no":
    print("Appointment canceled")
else:
    print("Invalid input.")
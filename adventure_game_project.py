print("Welcome to my text based adventure game!")
print("Your choices appear in ALL CAPS. Type one option to decide what happens next.")

first = input("You wake up in a bunker and spot a MAP, RADIO and KEYCARD. Which one do you pick up? ").upper()
second = ""
question = ""

if first == "MAP":
    second = input("You follow the map to three tunnels: DANGER, SUPPLY and UNKNOWN. Which path do you take? ").upper()
    if second == "DANGER":
        question = "Heat rises as the tunnel rumbles. Do you RUN or KEEP going? "
    elif second == "SUPPLY":
        question = "You find supply crates. Take FOOD or TOOLS? "
    elif second == "UNKNOWN":
        question = "You enter a dark cavern. Do you SHOUT or MOVE quietly? "

elif first == "RADIO":
    second = input("You hear a strange voice through the static. Do you CALL back, SEARCH for the source or IGNORE it? ").upper()
    if second == "CALL":
        question = "A robotic voice demands your identity. Do you LIE or tell the TRUTH? "
    elif second == "SEARCH":
        question = "You find a glowing device. Do you TAKE it or LEAVE it? "
    elif second == "IGNORE":
        question = "The radio sparks. Do you DROP it or FIX it? "

elif first == "KEYCARD":
    second = input("A door unlocks, revealing stairs. Do you go UP or STAY in the bunker? ").upper()
    if second == "UP":
        question = "You reach a locked hatch. Do you FORCE it or RETURN? "
    elif second == "STAY":
        question = "A control panel blinks. Do you activate system A or system B? "

if question == "":
    print("Invalid command.")
else:
    third = input(question).upper()
    valid_choices = {
        "DANGER": ["RUN", "KEEP"],
        "SUPPLY": ["FOOD", "TOOLS"],
        "UNKNOWN": ["SHOUT", "MOVE"],
        "CALL": ["LIE", "TRUTH"],
        "SEARCH": ["TAKE", "LEAVE"],
        "IGNORE": ["DROP", "FIX"],
        "UP": ["FORCE", "RETURN"],
        "STAY": ["A", "B"],
    }
    if third in valid_choices[second]:
        print(f"You chose {third}. To be continued...")
    else:
        print("Invalid command.")

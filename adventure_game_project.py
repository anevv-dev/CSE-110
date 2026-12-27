print("Welcome to my text based adventure game!")
print("Each levels are numbered and your choices appear in ALL CAPS. Type one option to decide what happens next ")

level_one_choice = input("You wake up in a bunker, and spot a MAP/RADIO/KEYCARD. Which one do you pick up? ")
choice = level_one_choice 

if level_one_choice.upper() == "MAP":
    print("you follow the map to three tunnels:DANGER, SUPPLY, and an UNKNOWN one. Which path do you take? ")
elif level_one_choice.upper() == "RADIO":
    print("You hear a strange voice through the static. Do you CALL back, SEARCH for the source, or IGNORE it? (CALL / SEARCH / IGNORE)")
elif level_one_choice.upper() == "KEYCARD":
    print("A door unlocks, revealing stairs. Do you go UP or STAY in the bunker? (UP / STAY) ")
else:
    print("invalid command.")

MAP = input("")
if MAP := "DANGER":
    print("Heat rises as the tunnel rumbles. Do you RUN or KEEP going? (RUN / KEEP) ")
elif MAP := input(""):
    if MAP := "SUPPLY":
        print("You find supply crates. Take FOOD or TOOLS? (FOOD / TOOLS) ")
    elif MAP := input(""):
        if MAP := "UNKNOWN":
            print("You enter a dark cavern. Do you SHOUT or MOVE quietly? (SHOUT / MOVE) ")
else:
    print("invalid command.")

RADIO = input("")
if RADIO := "CALL":
    print("A robotic voice demands your identity. Do you LIE or tell the TRUTH? (LIE / TRUTH) ")
elif RADIO := input(""):
    if RADIO := "SEARCH":
        print("You find a glowing device. Do you TAKE it or LEAVE it? (TAKE / LEAVE) ") 
    elif RADIO := input(""):
            if RADIO := "IGNORE":
                print("The radio sparks. Do you DROP it or FIX it? (DROP / FIX) ")
            else:
                print("invalid command")

if KEYCARD := input(""):
    if KEYCARD := "UP":
        print("You reach a locked hatch. FORCE it or RETURN? (FORCE / RETURN) ")
    elif KEYCARD := input(""):
        if KEYCARD := "STAY":
            print("A control panel blinks. Activate SYSTEM A or SYSTEM B? (A / B) ")
    else:
        print("invalid command")

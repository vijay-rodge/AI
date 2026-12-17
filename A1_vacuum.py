
# Assignment 1: Simple Reflex Agent - Vacuum Cleaner World

def vacuum_agent(location, status):
    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Move Right"
    else:
        return "Move Left"


# Environment
rooms = {
    "A": "Dirty",
    "B": "Dirty"
}

location = "A"

# Run the agent
for i in range(5):
    status = rooms[location]
    action = vacuum_agent(location, status)

    print("Location:", location)
    print("Status:", status)
    print("Action:", action)

    if action == "Suck":
        rooms[location] = "Clean"
    elif action == "Move Right":
        location = "B"
    elif action == "Move Left":
        location = "A"

    print("Rooms:", rooms)

print("Final Environment:", rooms)

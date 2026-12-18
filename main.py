
# =====================================================
# PROJECT: CREATURE INDEX (POKEDEX-STYLE)
# PROJECT NUMBER: P11
# REGISTER NUMBER: 7376252IT121
# =====================================================
MAX_TEAM_SIZE = 6
VALID_TYPES = ["Fire", "Water", "Grass", "Electric", "Rock"]
CREATURE_FILE = "creatures.txt"
TEAM_FILE = "team.txt"
def read_text(message):
    while True:
        value = input(message).strip()
        if value == "":
            print("Input cannot be empty.")
        elif "|" in value:
            print("The | character is not allowed.")
        else:
            return value

def read_int(message, minimum=1):
    while True:
        value = input(message).strip()
        try:
            number = int(value)
            if number < minimum:
                print("Enter a value greater than or equal to", minimum)
            else:
                return number

        except ValueError:
            print("Please enter a valid number.")

def read_type():
    while True:
        type_name = read_text("Enter creature type: ")

        for valid_type in VALID_TYPES:
            if type_name.lower() == valid_type.lower():
                return valid_type

        print("Invalid type.")
        print("Available types:", ", ".join(VALID_TYPES))

def load_creatures():
    creatures = []

    try:
        with open(CREATURE_FILE, "r") as file:
            lines = file.readlines()

        for line in lines[1:]:
            parts = line.strip().split("|")

            if len(parts) != 8:
                continue

            try:
                creature = {
                    "number": parts[0],
                    "name": parts[1],
                    "type": parts[2],
                    "hp": int(parts[3]),
                    "attack": int(parts[4]),
                    "defence": int(parts[5]),
                    "speed": int(parts[6]),
                    "evolves_to": parts[7]
                }

                if creature["type"] not in VALID_TYPES:
                    continue

                if creature["hp"] <= 0 or creature["attack"] <= 0:
                    continue

                if creature["defence"] <= 0 or creature["speed"] <= 0:
                    continue

                if find_creature_by_number(
                    creatures, creature["number"]
                ) is not None:
                    continue

                creatures.append(creature)

            except ValueError:
                continue

    except FileNotFoundError:
        print("Creature file not found. Starting with empty data.")

    return creatures

def save_creatures(creatures):
    with open(CREATURE_FILE, "w") as file:
        file.write(
            "No|Name|Type|HP|Attack|Defence|Speed|EvolvesTo\n"
        )

        for creature in creatures:
            line = (
                creature["number"] + "|" +
                creature["name"] + "|" +
                creature["type"] + "|" +
                str(creature["hp"]) + "|" +
                str(creature["attack"]) + "|" +
                str(creature["defence"]) + "|" +
                str(creature["speed"]) + "|" +
                creature["evolves_to"] + "\n"
            )

            file.write(line)

def find_creature_by_number(creatures, number):
    for creature in creatures:
        if creature["number"] == number:
            return creature

    return None

def display_creature_details(creature):
    print("\n========== CREATURE DETAILS ==========")

    print("Number     :", creature["number"])
    print("Name       :", creature["name"])
    print("Type       :", creature["type"])
    print("HP         :", creature["hp"])
    print("Attack     :", creature["attack"])
    print("Defence    :", creature["defence"])
    print("Speed      :", creature["speed"])
    print("Evolves To :", creature["evolves_to"])

def display_all_creatures(creatures):
    if len(creatures) == 0:
        print("No creatures available.")
        return

    print("\n========== ALL CREATURES ==========")

    print("No.   Name          Type       HP   Attack   Defence   Speed")

    for creature in creatures:
        print(
            creature["number"],
            creature["name"],
            creature["type"],
            creature["hp"],
            creature["attack"],
            creature["defence"],
            creature["speed"],
            sep="   "
        )

def search_creature(creatures):
    if len(creatures) == 0:
        print("No creatures available.")
        return

    print("\n1. Search by Name")
    print("2. Search by Number")

    choice = input("Enter choice: ").strip()

    found = False

    if choice == "1":
        name = read_text("Enter creature name: ")

        for creature in creatures:
            if creature["name"].lower() == name.lower():
                display_creature_details(creature)
                found = True

    elif choice == "2":
        number = read_text("Enter creature number: ")

        creature = find_creature_by_number(creatures, number)

        if creature is not None:
            display_creature_details(creature)
            found = True

    else:
        print("Invalid choice.")
        return

    if not found:
        print("Creature not found.")

def filter_by_type(creatures):
    if len(creatures) == 0:
        print("No creatures available.")
        return

    print("\nAvailable Types:")

    for type_name in VALID_TYPES:
        print(type_name)

    selected_type = read_type()

    count = 0

    print("\n========== FILTER RESULTS ==========")

    for creature in creatures:
        if creature["type"] == selected_type:
            display_creature_details(creature)
            count += 1

    print("\nTotal creatures found:", count)

def show_stat_comparison(stat_name, value1, value2, name1, name2):
    if value1 > value2:
        print(stat_name, ":", name1, "is higher")

    elif value2 > value1:
        print(stat_name, ":", name2, "is higher")

    else:
        print(stat_name, ": Both are equal")

def compare_creatures(creatures):
    if len(creatures) < 2:
        print("At least two creatures are required.")
        return

    number1 = read_text("Enter first creature number: ")
    number2 = read_text("Enter second creature number: ")

    if number1 == number2:
        print("Choose two different creatures.")
        return

    creature1 = find_creature_by_number(creatures, number1)
    creature2 = find_creature_by_number(creatures, number2)

    if creature1 is None or creature2 is None:
        print("One or both creatures were not found.")
        return

    name1 = creature1["name"]
    name2 = creature2["name"]

    print("\nComparing", name1, "and", name2)

    show_stat_comparison(
        "HP", creature1["hp"], creature2["hp"], name1, name2
    )

    show_stat_comparison(
        "Attack", creature1["attack"], creature2["attack"], name1, name2
    )

    show_stat_comparison(
        "Defence", creature1["defence"], creature2["defence"],
        name1, name2
    )

    show_stat_comparison(
        "Speed", creature1["speed"], creature2["speed"], name1, name2
    )

    total1 = (
        creature1["hp"] + creature1["attack"] +
        creature1["defence"] + creature1["speed"]
    )

    total2 = (
        creature2["hp"] + creature2["attack"] +
        creature2["defence"] + creature2["speed"]
    )

    print("\nTotal Stats:")
    print(name1, ":", total1)
    print(name2, ":", total2)

    if total1 > total2:
        print(name1, "has higher total stats!")

    elif total2 > total1:
        print(name2, "has higher total stats!")

    else:
        print("Both creatures have equal total stats!")

def show_evolution_chain(creatures):
    number = read_text("Enter creature number: ")

    current = find_creature_by_number(creatures, number)

    if current is None:
        print("Creature not found.")
        return

    visited = []

    print("\n========== EVOLUTION CHAIN ==========")

    while current is not None:

        if current["number"] in visited:
            print("\nEvolution cycle detected.")
            break

        visited.append(current["number"])

        print(current["name"], end="")

        next_number = current["evolves_to"]

        if next_number == "-":
            print("\nThis is the final evolution.")
            break

        next_creature = find_creature_by_number(
            creatures, next_number
        )

        if next_creature is None:
            print("\nEvolution information unavailable.")
            break

        print(" -> ", end="")
        current = next_creature

def has_type_advantage(attacker_type, defender_type):

    advantages = {
        "Fire": ["Grass"],
        "Water": ["Fire"],
        "Grass": ["Water"],
        "Electric": ["Water"],
        "Rock": ["Fire"]
    }

    if defender_type in advantages[attacker_type]:
        return True

    return False

def battle_creatures(creatures):
    if len(creatures) < 2:
        print("At least two creatures are required.")
        return

    number1 = read_text("Enter first creature number: ")
    number2 = read_text("Enter second creature number: ")

    if number1 == number2:
        print("Choose two different creatures.")
        return

    creature1 = find_creature_by_number(creatures, number1)
    creature2 = find_creature_by_number(creatures, number2)

    if creature1 is None or creature2 is None:
        print("Creature not found.")
        return

    hp1 = creature1["hp"]
    hp2 = creature2["hp"]

    name1 = creature1["name"]
    name2 = creature2["name"]

    print("\n========== BATTLE START ==========")
    print(name1, "VS", name2)

    # Faster creature attacks first.
    if creature1["speed"] >= creature2["speed"]:
        first = creature1
        second = creature2
        first_hp = hp1
        second_hp = hp2
    else:
        first = creature2
        second = creature1
        first_hp = hp2
        second_hp = hp1

    while first_hp > 0 and second_hp > 0:

        damage = first["attack"] - (second["defence"] // 2)

        if damage < 1:
            damage = 1

        if has_type_advantage(first["type"], second["type"]):
            damage = damage * 2
            print("Type advantage! Double damage!")

        second_hp = second_hp - damage

        if second_hp < 0:
            second_hp = 0

        print(
            first["name"], "attacks", second["name"],
            "for", damage, "damage!"
        )

        print(
            first["name"], "HP:", first_hp,
            "|", second["name"], "HP:", second_hp
        )

        if second_hp == 0:
            break

        # Change attacker and defender.
        first, second = second, first
        first_hp, second_hp = second_hp, first_hp

    if first_hp > 0:
        winner = first
        loser = second
    else:
        winner = second
        loser = first

    print("\n========== BATTLE RESULT ==========")
    print("Winner:", winner["name"])
    print("Loser :", loser["name"])

def load_team():
    team = []

    try:
        with open(TEAM_FILE, "r") as file:
            for line in file:
                number = line.strip()

                if number != "":
                    team.append(number)

    except FileNotFoundError:
        pass

    return team

def save_team(team):
    with open(TEAM_FILE, "w") as file:
        for number in team:
            file.write(number + "\n")

def display_team(creatures):
    team = load_team()

    if len(team) == 0:
        print("Your team is empty.")
        return

    print("\n========== YOUR TEAM ==========")

    for number in team:
        creature = find_creature_by_number(creatures, number)

        if creature is not None:
            print(number, "-", creature["name"])

def add_to_team(creatures):
    team = load_team()

    if len(team) >= MAX_TEAM_SIZE:
        print("Your team is already full.")
        return

    number = read_text("Enter creature number to add: ")

    creature = find_creature_by_number(creatures, number)

    if creature is None:
        print("Creature not found.")
        return

    if number in team:
        print("Creature already exists in your team.")
        return

    team.append(number)

    save_team(team)

    print(creature["name"], "added to your team!")

def remove_from_team(creatures):
    team = load_team()

    if len(team) == 0:
        print("Your team is empty.")
        return

    number = read_text("Enter creature number to remove: ")

    if number not in team:
        print("Creature not found in your team.")
        return

    team.remove(number)

    save_team(team)

    print("Creature removed successfully!")

def add_creature(creatures):
    print("\n========== ADD CREATURE ==========")

    number = read_text("Enter new number: ")

    if find_creature_by_number(creatures, number) is not None:
        print("Number already exists.")
        return

    name = read_text("Enter name: ")

    for creature in creatures:
        if creature["name"].lower() == name.lower():
            print("Name already exists.")
            return

    type_name = read_type()

    hp = read_int("Enter HP: ")
    attack = read_int("Enter Attack: ")
    defence = read_int("Enter Defence: ")
    speed = read_int("Enter Speed: ")

    evolves_to = input("Enter evolution number or -: ").strip()

    if evolves_to == "":
        evolves_to = "-"

    if evolves_to != "-":
        if "|" in evolves_to:
            print("Invalid evolution number.")
            return

        if find_creature_by_number(creatures, evolves_to) is None:
            print("Evolution target does not exist.")
            return

    creature = {
        "number": number,
        "name": name,
        "type": type_name,
        "hp": hp,
        "attack": attack,
        "defence": defence,
        "speed": speed,
        "evolves_to": evolves_to
    }

    creatures.append(creature)

    save_creatures(creatures)

    print("Creature added successfully!")

def edit_creature(creatures):
    number = read_text("Enter creature number to edit: ")

    creature = find_creature_by_number(creatures, number)

    if creature is None:
        print("Creature not found.")
        return

    display_creature_details(creature)

    print("\nEnter new details:")

    name = read_text("Enter new name: ")

    for other in creatures:
        if other["number"] != number:
            if other["name"].lower() == name.lower():
                print("Name already exists.")
                return

    type_name = read_type()

    hp = read_int("Enter new HP: ")
    attack = read_int("Enter new Attack: ")
    defence = read_int("Enter new Defence: ")
    speed = read_int("Enter new Speed: ")

    evolves_to = input("Enter evolution number or -: ").strip()

    if evolves_to == "":
        evolves_to = "-"

    if evolves_to == number:
        print("A creature cannot evolve into itself.")
        return

    if evolves_to != "-":
        if "|" in evolves_to:
            print("Invalid evolution number.")
            return

        if find_creature_by_number(creatures, evolves_to) is None:
            print("Evolution target does not exist.")
            return

    creature["name"] = name
    creature["type"] = type_name
    creature["hp"] = hp
    creature["attack"] = attack
    creature["defence"] = defence
    creature["speed"] = speed
    creature["evolves_to"] = evolves_to

    save_creatures(creatures)

    print("Creature updated successfully!")

def delete_creature(creatures):
    number = read_text("Enter creature number to delete: ")

    creature = find_creature_by_number(creatures, number)

    if creature is None:
        print("Creature not found.")
        return

    confirm = input(
        "Delete " + creature["name"] + "? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("Deletion cancelled.")
        return

    creatures.remove(creature)

    for other in creatures:
        if other["evolves_to"] == number:
            other["evolves_to"] = "-"

    # Remove deleted creature from team.
    team = load_team()

    if number in team:
        team.remove(number)
        save_team(team)

    save_creatures(creatures)

    print("Creature deleted successfully!")

def main():
    creatures = load_creatures()

    print("\n====================================")
    print("          CREATURE INDEX")
    print("====================================")

    print("Total creatures loaded:", len(creatures))

    while True:

        print("\n============== MAIN MENU ==============")
        print("1. Display All Creatures")
        print("2. Search Creature")
        print("3. Filter by Type")
        print("4. Compare Creatures")
        print("5. Evolution Chain")
        print("6. Battle Creatures")
        print("7. Display Team")
        print("8. Add Creature to Team")
        print("9. Remove Creature from Team")
        print("10. Add New Creature")
        print("11. Edit Creature")
        print("12. Delete Creature")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_all_creatures(creatures)

        elif choice == "2":
            search_creature(creatures)

        elif choice == "3":
            filter_by_type(creatures)

        elif choice == "4":
            compare_creatures(creatures)

        elif choice == "5":
            show_evolution_chain(creatures)

        elif choice == "6":
            battle_creatures(creatures)

        elif choice == "7":
            display_team(creatures)

        elif choice == "8":
            add_to_team(creatures)

        elif choice == "9":
            remove_from_team(creatures)

        elif choice == "10":
            add_creature(creatures)

        elif choice == "11":
            edit_creature(creatures)

        elif choice == "12":
            delete_creature(creatures)

        elif choice == "0":
            print("\nThank you for using Creature Index!")
            break

        else:
            print("Invalid choice. Please try again.")
main()

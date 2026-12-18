# Name: Bavadharani S
# Register Number: 7376252IT121
# Project: P11 - Creature Index
MAX_TEAM_SIZE=6
VALID_TYPES=["Fire","Water","Grass","Electric","Rock"]

def load_creatures():
    creatures=[]

    try:
        file=open("creatures.txt","r")
        lines=file.readlines()
        file.close()
        for line in lines[1:]:
            line=line.strip()
            parts=line.split("|")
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
            creatures.append(creature)

    except FileNotFoundError:
        print("Creature data file not found!")
        print("Starting with an empty creature list.")

    return creatures

def display_all_creatures(creatures):
    if len(creatures)==0:
        print("No creatures available.")
        return
    
    for creature in creatures:
        print(creature["number"],creature["name"])

def display_creature_details(creature):
    print("\n======== CREATURE DETAILS========")

    print("Number:", creature["number"])
    print("Name:", creature["name"])
    print("Type:", creature["type"])
    print("HP:", creature["hp"])
    print("Attack:", creature["attack"])
    print("Defence:", creature["defence"])
    print("Speed:", creature["speed"])
    print("Evolves Into:", creature["evolves_to"])

    print("======================================")

def search_creature(creatures):
    if len(creatures)==0:
        print("No creatures available.")
        return

    print("\n1.Search by Name")
    print("2.Search bu Number")

    choice=input("Enter your choice: ").strip()
    found=False

    if choice=="1":
        name=input("Enter creature name: ").strip()

        if name=="":
            print("Name cannot be empty.")
            return
             
        for creature in creatures:
            if creature["name"].lower()==name.lower():
                display_creature_details(creature)
                found=True
                break
    
    elif choice=="2":
        number=input("Enter creature number: ").strip()

        if number=="":
            print("Number cannot be empty.")
            return

        for creature in creatures:
            if creature["number"]==number:
                display_creature_details(creature)
                found=True
                break
    else:
        print("Invalid choice!")
        return
    
    if found==False:
        print("Creature not found!")


def filter_by_type(creatures):

    if len(creatures) == 0:
        print("No creatures available.")
        return

    print("\n========== FILTER BY TYPE ==========")

    print("Available Types:")

    for type_name in VALID_TYPES:
        print(type_name)

    selected_type = input("\nEnter creature type: ").strip()

    if selected_type == "":
        print("Type cannot be empty.")
        return

    valid = False

    for type_name in VALID_TYPES:

        if type_name.lower() == selected_type.lower():
            selected_type = type_name
            valid = True
            break

    if valid == False:
        print("Invalid creature type!")
        return

    count = 0

    print("\n==========", selected_type.upper(), "CREATURES ==========")

    for creature in creatures:

        if creature["type"] == selected_type:

            print(creature["number"], "-", creature["name"])

            count = count + 1

    print("\nTotal", selected_type, "Creatures:", count)





def main():
    print("======================================")
    print("             CREATURE INDEX")
    print("======================================")

    creatures=load_creatures()

    print("Total Creatures Loaded:",len(creatures))

    display_all_creatures(creatures)

    print("\n========== SEARCH CREATURE ==========")

    search_creature(creatures)

    print("\n========== FILTER CREATURES ==========")
    filter_by_type(creatures)

main()






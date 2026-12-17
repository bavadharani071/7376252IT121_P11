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
            lines=lines.strip()
            part=lines.split("|")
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





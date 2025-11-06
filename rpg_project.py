import random
import time

#Stat Index
NAME = 0
HP = 1
STRENGTH = 2
AGILITY = 3
INTELECT = 4

def main():
    print("Welcome Traveler!")
    time.sleep(1)

    character_class = c_class()
    character_stats = stat_generator(character_class)
    rooms = 0
    time.sleep(1)

    print("A legend tells of a dungeon said to hold many treasures,")
    time.sleep(2)
    print("The Dungeon also holds great and dangerous perils.")
    time.sleep(2)
    print("You enter the dungeon.")
    time.sleep(2)

    while True:
        print("As you walk in to the next room...")
        time.sleep(2)
        random_encounter(character_stats)
        rooms += 1
        if character_stats[HP] <= 0:
            print("You have fallen to the dungeon.")
            time.sleep(1)
            print(f"you enterd {rooms} rooms.")
            break
        if rooms >= 30:
            print("Congratulations, you made it to the end of the dungeon.")
            time.sleep(2)
            print("You found chests full of gold!")
            time.sleep(1)
            print(f"you enterd all {rooms} rooms.")
            break

def c_class():

    class_list = [ "Knight", "Archer", "Mage"]

    while True:
        player_class = input("Pick a class: Knight, Archer, Mage: ")
        
        if player_class.lower() == "knight":
            return class_list[0]
        elif player_class.lower() == "archer":
            return class_list[1]
        elif player_class.lower() == "mage":
            return class_list[2]
        else:
            print("invalid reesponse, please pick a class from the list.")
            time.sleep(1)


def stat_generator(character_class):
    class_stats = {
        #class = strength, agility, intelect
        "knight": ["Knight", 30, 3, 2, 1],
        "archer": ["Archer", 30, 1, 3, 2],
        "mage": ["Mage", 30, 1, 2, 3]
    }

    if character_class.lower() == "knight":
        return class_stats["knight"]
    elif character_class.lower() == "archer":
        return class_stats["archer"]
    elif character_class.lower() == "mage":
        return class_stats["mage"]

def random_encounter(character_stats):
    encounter_list = ["monster", "monster", "monster", "monster", "treasure", "trap", "trap"]
    encounter = random.choice(encounter_list)

    #Monster Encounter
    if encounter == "monster":
        monster(character_stats)
    #Treasure Encounter
    elif encounter == "treasure":
        treasure(character_stats)
    #Trap Encounter
    elif encounter == "trap":
        trap(character_stats)
            
def monster(character_stats):
    monster_list = {
        "Goblin": ["Goblin", 10, 1, 1, 1], 
        "Goblin": ["Goblin", 10, 1, 1, 1], 
        "Goblin": ["Goblin", 10, 1, 1, 1], 
        "Lizardfolk": ["Lizardfolk", 15, 2, 3, 2],
        "Ogre": ["Ogre", 15, 3, 1, 1], 
        "Hobgoblin": ["Hobgoblin", 15, 2, 2, 3]
    }

    monster_stats = random.choice(list(monster_list.values()))
    print(f"You run into a {monster_stats[NAME]}")
    time.sleep(2)
    print("Prepare for battle!")
    time.sleep(2)

    combat(character_stats, monster_stats)

def combat(character_stats, monster_stats):
    while True:
        dodge = 0
        while True:
            action = input(f"(You have {character_stats[HP]} HP) What will you do?: Attack, Shoot, Cast Spell, or dodge: ")
            time.sleep(1)

            if action.lower() == "attack":
                p_dice = random.randint(1, 6)
                p_roll = p_dice + character_stats[STRENGTH]

                m_dice = random.randint(1, 6)
                m_roll = m_dice + monster_stats[AGILITY]

                if p_roll >= m_roll:
                    damage = random.randint(1, 8) + character_stats[STRENGTH]
                    print(f"You swing and hit the monster and dealt {damage} damage.")
                    monster_stats[HP] -= damage
                    time.sleep(2)
                    break

                else:
                    print("You swing and you miss.")
                    time.sleep(2)
                    break

            if action.lower() == "shoot":
                p_dice = random.randint(1, 6)
                p_roll = p_dice + character_stats[AGILITY]

                m_dice = random.randint(1, 6)
                m_roll = m_dice + monster_stats[AGILITY]

                if p_roll >= m_roll:
                    damage = random.randint(1, 8) + character_stats[AGILITY]
                    print(f"You release an arrow and hit the monster and dealt {damage} damage.")
                    monster_stats[HP] -= damage
                    time.sleep(2)
                    break

                else:
                    print("You release an arrow and you miss.")
                    time.sleep(2)
                    break

            if action.lower() == "cast spell":
                p_dice = random.randint(1, 6)
                p_roll = p_dice + character_stats[INTELECT]

                m_dice = random.randint(1, 6)
                m_roll = m_dice + monster_stats[AGILITY]

                if p_roll >= m_roll:
                    damage = random.randint(1, 8) + character_stats[INTELECT]
                    print(f"Your spell hits the monster and dealt {damage} damage.")
                    monster_stats[HP] -= damage
                    time.sleep(2)
                    break

                else:
                    damage = random.randint(1, 8) + character_stats[INTELECT]
                    half_damage = int(damage / 2)
                    print(f"Your spell barley hit and delt {half_damage} damage.")
                    monster_stats[HP] -= half_damage
                    time.sleep(2)
                    break

            if action.lower() == "dodge":
                p_dice = random.randint(1, 6)
                p_roll = p_dice + character_stats[AGILITY]

                m_dice = random.randint(1, 6)
                m_roll = m_dice + monster_stats[INTELECT]

                if p_roll >= m_roll:
                    dodge = 5
                    print(f"You prepare to dodge the {monster_stats[NAME]} attack.")
                    time.sleep(2)
                    break

                else:
                    dodge = -5
                    print(f"You try to dodge the {monster_stats[NAME]} but you can't read them.")
                    time.sleep(2)
                    break

            else:
                print("invalid reesponse, please try again.")
                time.sleep(1)

        if monster_stats[HP] <= 0:
            print(f"you defeated the {monster_stats[NAME]}.")
            time.sleep(2)
            break

        m_dice = random.randint(1, 6)
        m_roll = m_dice + monster_stats[STRENGTH]

        p_dice = random.randint(1, 6)
        p_roll = p_dice + character_stats[AGILITY] + dodge

        if m_roll >= p_roll:
            damage = random.randint(1, 4) + monster_stats[STRENGTH]
            print(f"The {monster_stats[NAME]} hits you and dealt {damage} damage.")
            character_stats[HP] -= damage
            time.sleep(2)

        else:
            print(f"The {monster_stats[NAME]} swipes at you and misses.")
            time.sleep(2)


        if character_stats[HP] <= 0:
            break

def treasure(character_stats):
    treasure_list = ["Strength Braclet", "Agility Charm", "Informational Book", "Healing Potion"]
    treasure = random.choice(treasure_list)
    print("In the middle of the room you find a chest.")
    time.sleep(2)
    print(f"Inside that chest you find a {treasure}!")
    time.sleep(2)

    if treasure == "Strength Braclet":
        character_stats[STRENGTH] += 1
    if treasure == "Agility Charm":
        character_stats[AGILITY] += 1
    if treasure == "Informational Book":
        character_stats[INTELECT] += 1
    if treasure == "Healing Potion":
        character_stats[HP] += 10
        if character_stats[0] >= 30:
            character_stats[0] = 30

def trap(character_stats):
    trap_list = [
        "You find a large pit of fire.", 
        "You find the room is full of tiles and blowdarts holes in the walls.", 
        "You find a large pit of spikes activated by a pressure plate."
        ]
    trap = random.choice(trap_list)
    print(trap)
    time.sleep(2)
    while True:
        action = input(f"(You have {character_stats[HP]} HP) What will you do?: Jump Over or Disarm: ")
        time.sleep(1)
        
        if action.lower() == "jump over":
            dice = random.randint(1, 6)
            roll = dice + character_stats[STRENGTH]
            if roll >= 7:
                print(f"you rolled a {roll}, you succeded and jumped over the trap")
                time.sleep(2)
                break
            else:
                damage = random.randint(1, 4)
                print(f"you rolled a {roll}, you failed and took {damage} damage")
                time.sleep(2)
                character_stats[HP] -= damage
                break
                
        elif action.lower() == "disarm":
            
            dice = random.randint(1, 6)
            roll = dice + character_stats[AGILITY]
            if roll >= 7:
                print(f"you rolled a {roll}, you succeded and disarmed the trap")
                time.sleep(2)
                break
            else:
                damage = random.randint(1, 4)
                print(f"you rolled a {roll}, you failed and took {damage} damage")
                time.sleep(2)
                character_stats[HP] -= damage
                break
        else:
            print("invalid reesponse, please try again.")
            time.sleep(1)





if __name__ == "__main__":
    main()
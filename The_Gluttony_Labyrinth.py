import random

print("========DND presents : Let's eat in the Dungeon========")

pname = input("Enter your name HERO :")
#the classes have different stats though this is from an example given to us before I think of it as neat and put it in the code
classes = {
    "1": {"class": "Warrior", "hp": 150, "attack": 20, "defense": 15, "skill": "King's Roar"},
    "2": {"class": "Mage", "hp": 80, "attack": 15, "defense": 5, "skill": "Arcane Shot"},
    "3": {"class": "Rogue", "hp": 100, "attack": 25, "defense": 10, "skill": "Percision Strike"},
    "4": {"class": "Bard", "hp": 90, "attack": 15, "defense": 5, "skill": "Song of Perish"},
    "4": {"class": "Barbarian", "hp": 190, "attack": 23, "defense": 3, "skill": "Wild Swing"}
}

print("Please choose your class (cannot be changed till the end!)")

player = None  # for the class loop

while player is None:  
    choice = input("(1)WARRIOR, (2)MAGE, (3)ROGUE, (4)BARD, (5)BARBARIAN: ")
    
    player = classes.get(choice)
    if not player:
        print("Invalid choice. Please select 1, 2, 3, 4, or 5.")

level = 1
exp = 0
current_hp = player['hp'] # for showing hp in battle real time
crystals = 0
floor = 1
game_running = True 

print(f"\nYou selected: {player['class']} class")
print(f"HP: {player['hp']}, Attack: {player['attack']}, Defense: {player['defense']}")
print(f"Special skill: {player['skill']}")
print("now you're all set, let's begin your journey")
print("=" * 55)

print("\nLong ago, three Crystals of Sustenance kept the world" \
"\nbalanced—harvest, feast, growth, and peace. Then came Aldric" \
"\nthe Ravenous, a king who took the Crystals. At first he" \
"\nused it to help his people from monsters, however the constant use" \
"\nmade him mad he started to become violent, fearing the crystal" \
"\nwill be taken away from him he made a labyrinth where he " \
"\nslowly became a monster himself." \
"\n" \
"\nYou're a Seeker a person who put themself in danger seeking" \
"\nFame, Power, and Freedom." \
"\nDescend into The Glutton's Labyrinth. Find the three lost Crystals." \
"\nRestore them to the surface before the world consumes itself.")
print("Many already failed, Becareful.\n")

print("=" * 55)

print(f"{player['class']}: {pname}: level {level}")
print(f"HP: {current_hp}/{player['hp']}, Attack: {player['attack']}, Defense: {player['defense']}")

def Venture_onward():
    events = [
        ("a monster appears!", 50),
        ("something useful", 20),
        ("a trap was triggered!", 17),
        ("a merchant appears!", 25),
        ("an ominous enemy appears...", 5)
    ]
    roll = random.randint(1, 100) #gambling time! i mean this is for the random eencounters
    total = 0
    for event, chance in events:
        total += chance
        if roll <= total:
            print(f"\n{event}")
            return event
    return "nothing"
    
def fight(enemy_name, enemy_hp, enemy_attack, enemy_exp, enemy_gold):#here on wards is how the battle system is working
    global current_hp, exp, level, game_running

    print("\n" + "=" * 55)
    print("AN ENEMY HAS APPEARED!")
    print("=" * 55)
    print(f"Opponent: {enemy_name} | HP: {enemy_hp}")
    print(f"Enemy Attack: {enemy_attack}")

    enemy_current_hp = enemy_hp #shows the enemy hp realtime 

    while enemy_current_hp > 0 and current_hp > 0: #this is the battle loop 
        print(f"\nYour HP: {current_hp}/{player['hp']}")
        print(f"{enemy_name} HP: {enemy_current_hp}")
        print("\n1. Attack")
        print("2. Use Skill")#every character is supposed to have a unique effect but I don't know how to do that
        print("3. Run")
        
        action = input("> ")

        if action == "1":  
            damage = random.randint(player['attack'] - 5, player['attack'] + 5)
            enemy_current_hp -= damage
            print(f"\nYou hit {enemy_name} for {damage} damage!")
            
            if enemy_current_hp <= 0:
                print(f"\nYou defeated the {enemy_name}!")
                exp += enemy_exp
                print(f"Gained {enemy_exp} EXP!")
                # Level up check
                if exp >= level * 100:
                    level += 1
                    player['hp'] += 30
                    player['attack'] += 5
                    player['defense'] += 3
                    current_hp = player['hp']
                    print(f"\nLEVEL UP! Now level {level}!")
                    print(f"HP +30 | Attack +5 | Defense +3")
                return True
            
            # ofc we need to make the enemy attack else the game will be boring
            enemy_damage = random.randint(enemy_attack - 3, enemy_attack + 3)
            actual_damage = max(1, enemy_damage - player['defense'] // 2)
            current_hp -= actual_damage
            print(f"{enemy_name} hits you for {actual_damage} damage!")
            
            if current_hp <= 0:
                print("\nThis is where your journey ends...")
                return False
        
        elif action == "2":  
            print(f"\nYou use {player['skill']}!")
            skill_damage = random.randint(player['attack'] + 5, player['attack'] + 30)
            enemy_current_hp -= skill_damage
            print(f"It deals {skill_damage} damage to {enemy_name}!")
            
            if enemy_current_hp <= 0: 
                print(f"\nYou defeated the {enemy_name}!")
                exp += enemy_exp
                print(f"Gained {enemy_exp} EXP!")
                # Level up check
                if exp >= level * 100: #added the progression system like in rpg (I can't seem to add a new threshold for a new level)
                    level += 1
                    player['hp'] += 30
                    player['attack'] += 5
                    player['defense'] += 3
                    current_hp = player['hp']
                    print(f"\nLEVEL UP! Now level {level}!")
                return True
            
            # ofc we need to make the enemy attack else the game will be boring
            enemy_damage = random.randint(enemy_attack - 3, enemy_attack + 3)
            actual_damage = max(1, enemy_damage - player['defense'] // 2)
            current_hp -= actual_damage
            print(f"{enemy_name} hits you for {actual_damage} damage!")
            
            if current_hp <= 0:
                print("\nThis is where your journey ends...")
                return False
            
        elif action == "3":  # Run system
            if random.random() < 0.5:# could change the value in the future be cause it works well mosst of the time
                print("\nYou escaped successfully!")
                return True
            else:
                print("\nFailed to escape!")#this is to punish cowards that are running because of low health 
                enemy_damage = random.randint(enemy_attack - 3, enemy_attack + 3)
                actual_damage = max(1, enemy_damage - player['defense'] // 2)
                current_hp -= actual_damage
                print(f"{enemy_name} hits you for {actual_damage} damage!")
                
                if current_hp <= 0:
                    print("\nThis is where your journey ends...")
                    return False
        else:
            print("Invalid choice!")
    
    return True

#the gameplay loop is like a dnd style gamplay where the player goes a linear path with encounters on the way be it bad or good
while game_running and floor <= 10 and crystals < 3 and current_hp > 0:
    print(f"\n{'='*20} FLOOR {floor} {'='*20}")
    print(f"HP: {current_hp}/{player['hp']} | Level: {level} | EXP: {exp}")
    print(f"Crystals: {crystals}/3")
    
    print("\n            " + "="*30 + "            ")
    print("choose your action")
    print("(1)Venture onward")
    print("(2)Item")
    print("(3)Equip")
    print("(4)Bail")
    
    action = input("> ")

    if action == "1":
        result = Venture_onward()

        if result == "a monster appears!":
            monsters = [
                ("Goblin", 40, 10, 30, 20),
                ("Wolf", 50, 12, 40, 25),
                ("Orc", 70, 15, 60, 35)
            ]
            enemy = random.choice(monsters)
            fight_result = fight(enemy[0], enemy[1], enemy[2], enemy[3], enemy[4])
            
            if not fight_result:
                game_running = False
                break
            #everything else coming soon because there are still no groupings and this is my contribution done#   G a m e _ D u n g e o n c r a w l  
 
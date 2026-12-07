import random

roles = ["Knight", "Wizard", "Healer", "Gnome"]
order = roles
random.shuffle(order)

player_num = int(input("Please input which player you would like to be [1/2/3/4]: "))

while True:
    if player_num == 1:
        break
    elif player_num == 2:
        break
    elif player_num == 3:
        break
    elif player_num == 4:
        break
    else:
        player_num = int(input("Please input a number either 1, 2, 3, or 4. Containing no spaces, (must be a digit): "))

temp = player_num
player_num -= 1

positions = ["First", "Second", "Third", "Last"]

print(f"You are the {order[player_num]} going {positions[player_num]}.")
player_num = temp

dragon_health = 100
healer_health = 80
knight_health = 70
gnome_health = 60
wizard_health = 65

healer_deck = [2,3,4,5,6,7,8,9,10,11,12,13]
magic_deck = [2,3,4,5,6,7,8,9,10,11,12,13]
attack_deck = [2,3,4,5,6,7,8,9,10,11,12,13,2,3,4,5,6,7,8,9,10,11,12,13]

#dice is random.randint(1,6)
dragon_dice = [10,20,40,16,32,40]

knight_skills = ["Basic Attack", "Sleep", "Shield", "Sneak Attack"]
healer_skills = ["Basic Attack", "Sleep", "Heal", "Resurrect", "Group Heal", "Slice"]
gnome_skills = ["Basic Attack", "Sleep", "Copy", "Snooze"]
wizard_skills = ["Basic Attack", "Sleep", "Flame", "Double Damage", "Shield", "Resurrection", "Goodnight"]
dragon_skills = ["Fire Breath", "Snatch", "Mirror"]

def player_knight(dragon_health,attack_deck,magic_deck,player_health):
    choice = input(f"What move are you doing for this turn\t[Basic Attack, Sleep, Shield, Sneak Attack]\nIf you would like a description, type 'description': ")
    choice = choice.lower()
    while True:
        if choice == "basic attack":
            attack_deck_length = len(attack_deck)
            attack = random.randint(0,attack_deck_length)
            attack -= 1
            num = attack_deck[attack] + 5
            attack_deck.remove[attack]
            dragon_health = dragon_health - num
            print(f"You swing your sword at the dragon, taking off {num} health.")
            k_attack = num
            return dragon_health
        elif choice == "sleep":
            print("You skip you turn, healing 5.")
            player_health += 5
            return player_health
        elif choice == "shield":
            magic_deck_length = len(magic_deck_length)
            shield_pick = random.randint(0,magic_deck_length)
            shield_pick -= 1
            shield = magic_deck[shield_pick]
            magic_deck.remove[shield_pick]
            print(f"You got a shield of {shield}.")
            return shield
        elif choice == "sneak attack":
            attack_deck_length = len(attack_deck)
            attack = random.randint(0,attack_deck_length)
            attack -= 1
            num = attack_deck[attack]
            attack_deck.remove[attack]
            if num >= 10:
                attack_deck_length = len(attack_deck)
                attack2 = random.randint(0, attack_deck_length)
                attack2 -= 1
                num2 = attack_deck[attack2] + 5
                attack_deck.remove[attack2]
                attack_deck_length = len(attack_deck)
                attack25 = random.randint(0, attack_deck_length)
                attack25 -= 1
                num2 = attack_deck[attack25]
                attack_deck.remove[attack25]
                dragon_health = dragon_health - num2
                print(f"You sneak behind the dragon, it doesn't notice. You pull out your sword and attack the unaware dragon, dealing {num2} damage.")
                k_attack = num2
                return dragon_health
            else:
                attack_deck_length = len(attack_deck)
                d_attack = random.randint(0, attack_deck_length)
                d_attack -= 1
                num3 = attack_deck[d_attack]
                player_health -= num3
                print(f"You sneak behind the dragon. It notices and attacks you instead, dealing {num3} damage to you.")
                return player_health

        else:
            choice = input(f"What move are you doing for this turn\t[Basic Attack, Sleep, Shield, Sneak Attack]\nIf you would like a description, type 'description': ")
            choice = choice.lower()




            
while dragon_health > 0:
    if player_num == 1:
        if order[0] == "Knight":
            player_knight(dragon_health, attack_deck, magic_deck, knight_health)
    else:
        pass

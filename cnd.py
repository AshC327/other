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

k_attack = 0
h_attack = 0
g_attack = 0
w_attack = 0
k_shield = 0
h_shield = 0
g_shield = 0
w_shield = 0

p_alive = True
k_alive = True
h_alive = True
g_alive = True
w_alive = True

def player_knight(dragon_health,attack_deck,magic_deck,player_health,k_shield,p_alive,k_alive):
    k_attack = 0
    choice = input(f"What move are you doing for this turn\t[Basic Attack, Sleep, Shield, Sneak Attack]nIf you would like a description, type 'description': ")
    choice = choice.lower()
    while True:
        if choice == "description":
            choice = input(f"Now that you know what the moves are, what move are you doing for this turn\t[Basic Attack, Sleep, Shield, Sneak Attack]: ")
            choice = choice.lower()
        if choice == "basic attack":
            if len(attack_deck) <= 0:
                attack_deck = [2,3,4,5,6,7,8,9,10,11,12,13,2,3,4,5,6,7,8,9,10,11,12,13]
            num = attack_deck.pop(random.randrange(len(attack_deck)))
            num +=  5
            dragon_health = dragon_health - num
            print(f"You swing your sword at the dragon, taking off {num} health.")
            k_attack = num
            return dragon_health, k_attack, attack_deck, magic_deck, player_health, k_shield, p_alive,k_alive
        elif choice == "sleep":
            player_health += 5
            if player_health > 70:
                player_health = 70
            print(f"You skip you turn, healing 5. You are now at {player_health} health.")
            return dragon_health, k_attack, attack_deck, magic_deck, player_health, k_shield, p_alive,k_alive
        elif choice == "shield":
            if len(magic_deck) <= 0:
                magic_deck = [2,3,4,5,6,7,8,9,10,11,12,13]
            if k_shield > 0:
                temp = k_shield
                k_shield = magic_deck.pop(random.randrange(len(magic_deck))) 
                print(f"You got a shield of {k_shield}, making your shield a total of {k_shield + temp}")
                k_shield += temp
            else:
                k_shield = magic_deck.pop(random.randrange(len(magic_deck)))
                print(f"You got a shield of {k_shield}.")
            return dragon_health, k_attack, attack_deck, magic_deck, player_health, k_shield, p_alive,k_alive
        elif choice == "sneak attack":
            if len(magic_deck) <= 0:
                magic_deck = [2,3,4,5,6,7,8,9,10,11,12,13]
            num1 = magic_deck.pop(random.randrange(len(magic_deck)))
            if num1 >= 10:
                if len(attack_deck) <= 0:
                    attack_deck = [2,3,4,5,6,7,8,9,10,11,12,13,2,3,4,5,6,7,8,9,10,11,12,13]
                num2 = attack_deck.pop(random.randrange(len(attack_deck)))
                num2 += 5
                if len(attack_deck) <= 0:
                    attack_deck = [2,3,4,5,6,7,8,9,10,11,12,13,2,3,4,5,6,7,8,9,10,11,12,13]
                num2_5 = attack_deck.pop(random.randrange(len(attack_deck)))
                sum = num2 + num2_5
                dragon_health = dragon_health - sum
                print(f"You sneak behind the dragon, it doesn't notice. You pull out your sword and attack the unaware dragon, dealing {sum} damage.")
                k_attack = sum
                return dragon_health, k_attack, attack_deck, magic_deck, player_health, k_shield, p_alive,k_alive
            else:

                #i think it works

                if len(attack_deck) <= 0:
                    attack_deck = [2,3,4,5,6,7,8,9,10,11,12,13,2,3,4,5,6,7,8,9,10,11,12,13]
                num3 = attack_deck.pop(random.randrange(len(attack_deck)))
                s_temp = k_shield 
                if k_shield > 0:
                    if s_temp - num3 <= 0:
                        num3 -= s_temp
                        player_health -= num3
                        print(f"Your shield of {k_shield} breaks and the dragon deals {num3} damage. You are now at {player_health} health.")
                        k_shield = 0
                    else: 
                        s_temp -= num3
                        print(f"Your shield weakens from {k_shield} to {s_temp}")
                        k_shield = s_temp
                else:
                    player_health -= num3
                    print(f"You sneak behind the dragon. It notices and attacks you instead, dealing {num3} damage to you. You are now at {player_health} health.")
                    if player_health <= 0:
                        p_alive = False
                        k_alive = False
                        print("The dragon finishes you off, you are dead.")
                return dragon_health, k_attack, attack_deck, magic_deck, player_health, k_shield, p_alive,k_alive
        else:
            choice = input(f"\nINVALID INPUT\nWhat move are you doing for this turn\t[Basic Attack, Sleep, Shield, Sneak Attack]\nIf you would like a description, type 'description': ")
            choice = choice.lower()





def player_healer(dragon_health, attack_deck, healer_deck, player_health, h_shield, p_alive, knight_health, wizard_health, gnome_health, h_alive):
    choice = input(f"What move are you doing for this turn\t[Basic Attack, Sleep, Heal, Resurrect, Group Heal, Slice]\nIf you would like a description, type 'description': ")
    choice = choice.lower()
    if choice == "basic attack":
        if len(attack_deck) <= 0:
            attack_deck = [2,3,4,5,6,7,8,9,10,11,12,13,2,3,4,5,6,7,8,9,10,11,12,13]
        num = attack_deck.pop(random.randrange(len(attack_deck)))
        num -= 2
        dragon_health = dragon_health - num
        print(f"You pull out a  trusty old stick in your pocket and attack the dragon, taking off {num} health.")
        h_attack = num
        return dragon_health, attack_deck, healer_deck, player_health, h_shield, p_alive, knight_health, wizard_health, gnome_health, h_attack, h_alive
    elif choice == "sleep":
        player_health += 5
        if player_health > 80:
            player_health = 80
        print(f"You skip you turn, healing 5. You are now at {player_health} health.")
        return dragon_health, attack_deck, healer_deck, player_health, h_shield, p_alive, knight_health, wizard_health, gnome_health, h_attack, h_alive
    elif choice == "heal":
        choice2 = input("Who would you like to heal? [Knight, Wizard, Gnome]: ")
        choice2 = choice2.lower()
        while True:
            if choice2 == "knight":
                if len(healer_deck) <= 0:
                    healer_deck = [2,3,4,5,6,7,8,9,10,11,12,13]
                heal = healer_deck.pop(random.randrange(len(healer_deck)))
                knight_health += heal
                if knight_health >= 70:
                    knight_health = 70
                print(f"You heal the Knight {heal} health. They are now at {knight_health} health.")
                return dragon_health, attack_deck, healer_deck, player_health, h_shield, p_alive, knight_health, wizard_health, gnome_health, h_attack, h_alive
            elif choice2 == "wizard":
                pass
            elif choice2 == "gnome":
                pass
            else:
                choice2 = input("\nINVALID INPUT\nWho would you like to heal? [Knight, Wizard, Gnome]: ")
                choice2 = choice2.lower()

    





            
while dragon_health > 0:

    if player_num == 1:
        if p_alive == True:
            if order[0] == "Knight":
                dragon_health, k_attack, attack_deck, magic_deck, knight_health, k_shield, p_alive,k_alive = player_knight(dragon_health, attack_deck, magic_deck, knight_health,k_shield,p_alive,k_alive)
            else: #Testing purposes
                dragon_health, k_attack, attack_deck, magic_deck, knight_health, k_shield, p_alive,k_alive = player_knight(dragon_health, attack_deck, magic_deck, knight_health,k_shield,p_alive,k_alive)
        else:
            print("You are dead, and dead people can't fight dragons.")
    else:
        pass
    print("done")

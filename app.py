# Base Character class (the parent class that all character types inherit from)
import random

class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
    # Basic attack method used by all characters
    def attack(self, opponent):
        
        # Check if opponent is evading
        if hasattr(opponent, "evading") and opponent.evading:
            print(f"{opponent.name} evaded the attack!")
            opponent.evading = False
            return
        
        # Check if opponent is blocking
        if hasattr(opponent, "blocking") and opponent.blocking:
            print(f"{opponent.name} blocked the damage!")
            opponent.blocking = False
            return
        
        # Generate random damage within ±5 of attack power
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)
        opponent.health -= damage
        
        # Check if opponent is defeated
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    # Generic heal method        
    def heal(self, amount):
        self.health = min(self.health + amount, self.max_health)
        print(f"{self.name} heals for {amount} HP!")

    # Display current character statistics
    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
        self.battle_cry_used = False
    
    # Special ability that deals fixed damage    
    def shield_bash(self, opponent):
        damage = 30
        opponent.health -= damage
        
        print(f"{self.name} uses Shield Bash!")
        print(f"{opponent.name} takes {damage} damage from Shield Bash!")
        
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    # Increases attack power once per game    
    def battle_cry(self):
        
        if not self.battle_cry_used:
            self.attack_power += 10
            self.battle_cry_used = True
            
            print(f"{self.name} uses Battle Cry!")
            print(f"Attack power increased to {self.attack_power}!")
        
        else:
            print(f"{self.name} has already used Battle Cry!")

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
    
    # Powerful magic attack    
    def fireball(self, opponent):
        damage = 50
        opponent.health -= damage
        
        print(f"{self.name} casts Fireball!")
        print(f"{opponent.name} takes {damage} fire damage!")
        
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    # Special healing spell    
    def heal_spell(self):
        heal_amount = 40
        self.health = min(self.health + heal_amount, self.max_health)
        
        print(f"{self.name} heals for {heal_amount} HP!")

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    # Wizard regenerates health every turn
    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Archer class (inherits from Character)
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=30)
        self.evading = False
        
    # Double damage attack    
    def quick_shot(self, opponent):
        damage = self.attack_power * 2
        
        opponent.health -= damage
        
        print(f"{self.name} does double arrow attack!")
        print(f"{opponent.name} takes {damage}!")
        
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    # Evades the next incoming attack    
    def evade(self):
        self.evading = True
        print(f"{self.name} evades the next attack!")    

# Paladin class (inherits from Character)
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=20)
        self.blocking = False
    
    # Enhanced attack with bonus holy damage    
    def holy_strike(self, opponent):
        bonus_damage = 20
        damage = self.attack_power + bonus_damage
        
        opponent.health -= damage
        
        print(f"{self.name} uses Holy Strike!")
        print(f"{opponent.name} takes {damage} holy damage!")
        
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    # Blocks the next incoming attack    
    def divine_shield(self):
        self.blocking = True
        print(f"{self.name} blocks the next attack!")

# Allows the player to choose a character class
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

# Main battle loop
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        # Basic attack
        if choice == '1':
            player.attack(wizard)
        # Special abilities based on character class
        elif choice == '2':
            if isinstance(player, Warrior):
                print("1. Shield Bash")
                print("2. Battle Cry")
                
                ability = input("Choose an ability: ")
                
                if ability == '1':
                    player.shield_bash(wizard)
                elif ability == '2':
                    player.battle_cry()
                    
            elif isinstance(player, Mage):
                print("1. Fireball")
                print("2. Heal Spell")
                
                ability = input("Choose an ability: ")
                
                if ability == '1':
                    player.fireball(wizard)
                elif ability == '2':
                    player.heal_spell()
                    
            elif isinstance(player, Archer):
                print("1. Quick Shot")
                print("2. Evasion")
                
                ability = input("Choose an ability: ")
                
                if ability == '1':
                    player.quick_shot(wizard)
                elif ability == '2':
                    player.evade()
                    
            elif isinstance(player, Paladin):
                print("1. Holy Strike")
                print("2. Divine Shield")
                
                ability = input("Choose an ability: ")
                
                if ability == '1':
                    player.holy_strike(wizard)
                elif ability == '2':
                    player.divine_shield()
        # Basic heal action           
        elif choice == '3':
            player.heal(20)
        elif choice == '4':
            player.display_stats()
            continue
        else:
            print("Invalid choice. Try again.")
        # Wizard's turn
        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)
        # Check if player lost
        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            print(f"The wizard {wizard.name} is victorious!")
            break
    # Check if player won
    if wizard.health <= 0:
        print(f"The wizard {wizard.name} has been defeated!")
        print(f"{player.name} wins the battle!")

# Main game function
def main():
    # Create player character
    player = create_character()
    
    # Create enemy wizard
    wizard = EvilWizard("The Dark Wizard")
    
    # Start battle
    battle(player, wizard)

# Run the game if this file is executed directly
if __name__ == "__main__":
    main()
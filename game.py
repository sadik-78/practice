from abc import ABC, abstractmethod


class Character(ABC):
    def __init__(self, name: str, health: int):
        self.name = name
        self.__health = health

    def get_health(self) -> int:
        return self.__health

    def take_damage(self, damage: int):
        if damage > 0:
            self.__health = max(0, self.__health - damage)
            print(f"{self.name} took {damage} damage! Remaining HP: {self.__health}")

    def heal(self, amount: int):
        if amount > 0:
            self.__health += amount
            print(f"{self.name} healed for {amount} HP! Current HP: {self.__health}")


    @abstractmethod
    def attack(self, target: "Character"):
        pass


class Warrior(Character):
    def __init__(self, name: str, health: int, sword_damage: int):
        super().__init__(name, health)
        self.sword_damage = sword_damage


    def attack(self, target: Character):
        print(f"[Warrior] {self.name} slashes {target.name} with a broadsword!")
        target.take_damage(self.sword_damage)


class Mage(Character):
    def __init__(self, name: str, health: int, spell_power: int, mana: int):
        super().__init__(name, health)
        self.spell_power = spell_power
        self.mana = mana

    def attack(self, target: Character):
        if self.mana >= 10:
            self.mana -= 10
            print(f"[Mage] {self.name} casts Fireball at {target.name}! (Mana left: {self.mana})")
            target.take_damage(self.spell_power)
        else:
            print(f"[Mage] {self.name} is out of mana and cannot cast a spell!")



if __name__ == "__main__":
    warrior = Warrior("Arthur", health=150, sword_damage=25)
    mage = Mage("Merlin", health=100, spell_power=40, mana=30)

    print(f"{warrior.name} HP: {warrior.get_health()} | {mage.name} HP: {mage.get_health()}")
    print("-" * 50)

  
    party = [warrior, mage]
    target_dummy = Warrior("Training Dummy", health=200, sword_damage=5)

    for hero in party:
        hero.attack(target_dummy)

    print("-" * 50)
    mage.heal(20)
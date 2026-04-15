class Hero:
    def __init__(self, name, health, armor, weapon, attack_power):
        self.name = name 
        self.health = health
        self.armor = armor 
        self.weapon = weapon
        self.attack_power = attack_power
    
    def attack(self):
        print(f"{self.name} атакует {"Зомби"} с помощью {self.weapon}!")
        print(f"Нанесенно урона: {self.attack_power}")
    def greet(self):
        print(f"Привет, я {self.name}, готов к сражению!")
    
hero = Hero("Алекс", 100, 75, "Меч", 25)
hero2 = Hero("Зомби", 75, 20, "Когти", 5)

hero.greet()
hero.attack()






    

        
   

        


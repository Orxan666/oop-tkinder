class Weapon:
    metal = "cobalt"
    
    def __init__(self, bullet_count):
        self.bullet_count = bullet_count

class MachineGun(Weapon):
    power = 20
    name = "M416"
    
    def __init__(self):
        super().__init__(30)

class Sniper(Weapon):
    power = 40
    name = "AWM"
    
    def __init__(self):
        super().__init__(5)

class Soldier:
    health = 100
    max_health = 100
    
    def __init__(self, name: str, weapon):
        self.name = name
        self.weapon = weapon
        self.health = self.max_health
    
    def fire(self, enemy):
        if self.weapon.bullet_count > 0:
            enemy.health -= self.weapon.power
            self.weapon.bullet_count -= 1
            return True
        return False
    
    def __len__(self):
        return self.weapon.bullet_count
    
    def is_alive(self):
        return self.health > 0
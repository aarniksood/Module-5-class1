class fighter:
    height = 50
    width = 25
    
    def __init__(self, name, style, health):
        self.name = name
        self.style = style
        self.health = health

Ryu = fighter("Ryu", "Fire", 100)
Dan = fighter("Dan", "Electric", 80)
Karin = fighter("Karin", "Martial Arts", 120)

print(Ryu.name, Ryu.style, Ryu.health)
print(Dan.name, Dan.style, Dan.health)
print(Karin.name, Karin.style, Karin.health)
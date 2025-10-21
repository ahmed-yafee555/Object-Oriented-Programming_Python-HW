class Robots:
    
    Creator = "Ahmed Yafee"
    
    def __init__(self, name, role):
        self.name = name
        self.role = role
        
        
    def RobotsDetails(self):
        return f"(I am {self.name}. I was created by {Robots.Creator}. I am a {self.role})"
        
        
robo1 = Robots("Robocop1", "Police")

robo2 = Robots("Robocop2", "Police")

robo3 = Robots("Robodoctor1", "Doctor")

robo4 = Robots("Robodoctor2", "Doctor")

robo5 = Robots("Roboengineer1", "Engineer")

robo6 = Robots("Roboengineer2", "Engineer")

print(robo1.name)
print(robo2.role)

print(Robots.Creator)
print(robo1.RobotsDetails())
print(robo2.RobotsDetails())
print(robo3.RobotsDetails())
print(robo4.RobotsDetails())
print(robo5.RobotsDetails())
print(robo6.RobotsDetails())
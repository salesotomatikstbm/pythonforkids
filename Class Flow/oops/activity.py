class Robot:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def speak(self):
        print(f"I am {self.name}, your {self.color} robot!")

    def dance(self):
        print(f"{self.name} is doing the moonwalk!")

# Create instance outside the class
robot1 = Robot("Zoomer", "green")
robot1.speak()
robot1.dance()
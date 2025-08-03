class Robot:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def speak(self):
        print(f"I am {self.name}, your {self.color} robot!")

# Create two Robot instances
robot1 = Robot("RoboMax", "blue")
robot2 = Robot("Sparkle", "red")

# Call the speak() method on each robot
robot1.speak()
robot2.speak()
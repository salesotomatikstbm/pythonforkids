class Robot:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def speak(self):
        print(f"I am {self.name}, your {self.color} robot!")


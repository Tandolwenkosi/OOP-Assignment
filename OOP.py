# A simple class to represent a PS5 console
class PS5:
    def __init__(self, model, storage):
        self.model = model
        self.storage = storage

    def start_game(self, game_name):
        print(self.model + " is starting the game: " + game_name)
# Create a PS5 object
my_console = PS5("PS5 Slim", "1TB")
# Use the method to start a game
my_console.start_game("Spider-Man 2")

# Base class for gaming devices (Activity 2)
class GamingDevice:
    def play(self):
        print("Playing a game...")
# PS5 class with its own play method
class PS5:
    def play(self):
        print("Launching game on PS5 🎮")
# Nintendo Switch class with its own play method
class NintendoSwitch:
    def play(self):
        print("Launching game on Nintendo Switch 🎮")
# Xbox class with its own play method
class Xbox:
    def play(self):
        print("Launching game on Xbox 🎮")
# Create a list of gaming devices
devices = [PS5(), NintendoSwitch(), Xbox()]
# Loop through each device and call its play method
for device in devices:
    device.play()
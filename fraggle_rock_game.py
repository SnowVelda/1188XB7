#!/usr/bin/env python3
"""
Fraggle Rock Exploration Game
Explore the magical world of Fraggle Rock with all your favorite characters!
"""

import random
import sys

class Character:
    """Represents a character in the game"""
    def __init__(self, name, description, personality):
        self.name = name
        self.description = description
        self.personality = personality
        self.inventory = []

    def add_item(self, item):
        self.inventory.append(item)

    def has_item(self, item):
        return item in self.inventory

class Location:
    """Represents a location in the game"""
    def __init__(self, name, description, characters=None, items=None, connections=None):
        self.name = name
        self.description = description
        self.characters = characters or []
        self.items = items or []
        self.connections = connections or {}
        self.visited = False

    def add_connection(self, direction, location):
        self.connections[direction] = location

class FraggleRockGame:
    """Main game class"""

    def __init__(self):
        self.player = None
        self.current_location = None
        self.locations = {}
        self.characters = {}
        self.game_over = False
        self.initialize_game()

    def initialize_game(self):
        """Set up all characters, locations, and connections"""
        self.create_characters()
        self.create_locations()
        self.setup_connections()

    def create_characters(self):
        """Create all the Fraggle Rock characters"""
        # Main Fraggles (playable)
        self.characters['Gobo'] = Character(
            'Gobo Fraggle',
            'An adventurous explorer who loves Uncle Matt\'s postcards',
            'brave and curious'
        )
        self.characters['Red'] = Character(
            'Red Fraggle',
            'An energetic and athletic Fraggle who loves to swim and compete',
            'competitive and energetic'
        )
        self.characters['Mokey'] = Character(
            'Mokey Fraggle',
            'An artistic and gentle Fraggle who loves nature and painting',
            'artistic and peaceful'
        )
        self.characters['Wembley'] = Character(
            'Wembley Fraggle',
            'An indecisive but loyal friend who works for the Trash Heap',
            'indecisive but friendly'
        )
        self.characters['Boober'] = Character(
            'Boober Fraggle',
            'A cautious Fraggle who loves cooking and doing laundry',
            'cautious and worried'
        )

        # Other characters
        self.characters['Uncle Matt'] = Character(
            'Uncle Traveling Matt',
            'Gobo\'s uncle exploring Outer Space (the human world)',
            'adventurous and confused by humans'
        )
        self.characters['Junior Gorg'] = Character(
            'Junior Gorg',
            'The son of the Gorg King and Queen, thinks he owns the universe',
            'proud but lonely'
        )
        self.characters['Ma Gorg'] = Character(
            'Ma Gorg',
            'The Queen of the Universe, Junior\'s mother',
            'regal and caring'
        )
        self.characters['Pa Gorg'] = Character(
            'Pa Gorg',
            'The King of the Universe, Junior\'s father',
            'kingly and protective'
        )
        self.characters['Doc'] = Character(
            'Doc',
            'The inventor who lives in the workshop above Fraggle Rock',
            'kind and inventive'
        )
        self.characters['Sprocket'] = Character(
            'Sprocket',
            'Doc\'s dog who is aware of the Fraggles',
            'curious and loyal'
        )
        self.characters['Marjory'] = Character(
            'Marjory the Trash Heap',
            'The all-knowing oracle made of trash',
            'wise and all-knowing'
        )

    def create_locations(self):
        """Create all the locations in the game"""

        # Fraggle Rock locations
        self.locations['Great Hall'] = Location(
            'The Great Hall',
            'The central gathering place of Fraggle Rock. Music echoes through the cavern as Fraggles dance and play. Colorful crystals light up the rocky walls.',
            characters=['Wembley'],
            items=['radish', 'Doozer stick', 'music stone']
        )

        self.locations['Gobo\'s Room'] = Location(
            'Gobo\'s Room',
            'A cozy cave filled with Uncle Matt\'s postcards pinned to the walls. Adventure gear is scattered about.',
            items=['Uncle Matt\'s postcard', 'explorer map', 'flashlight']
        )

        self.locations['Swimming Pool'] = Location(
            'The Fraggle Rock Swimming Pool',
            'A vast underground pool with crystal-clear water. Red Fraggle\'s favorite spot!',
            characters=['Red'],
            items=['swimming goggles', 'trophy']
        )

        self.locations['Mokey\'s Garden'] = Location(
            'Mokey\'s Garden Cave',
            'A peaceful cave filled with glowing plants and beautiful rock formations. Mokey\'s paintings decorate the walls.',
            characters=['Mokey'],
            items=['paint brush', 'meditation stone', 'flower']
        )

        self.locations['Boober\'s Nook'] = Location(
            'Boober\'s Nook',
            'A warm, steamy cave filled with laundry lines and cooking pots. The smell of radish stew fills the air.',
            characters=['Boober'],
            items=['soup ladle', 'clean socks', 'worry stone']
        )

        self.locations['Doozer Construction'] = Location(
            'Doozer Construction Site',
            'Tiny Doozers in hard hats are building intricate structures from radish dust. They work with purpose and precision.',
            items=['Doozer tower', 'tiny hard hat', 'blueprint']
        )

        self.locations['Trash Heap'] = Location(
            'Marjory the Trash Heap',
            'A mystical mound of trash surrounded by an eerie glow. Marjory\'s wise presence fills the air.',
            characters=['Marjory'],
            items=['oracle scroll', 'mystical trash']
        )

        # Gorg's territory
        self.locations['Gorg Garden'] = Location(
            'The Gorg\'s Garden',
            'An enormous garden from a Fraggle\'s perspective. Giant radishes grow here, tended by the Gorgs. Watch out for Junior!',
            characters=['Junior Gorg'],
            items=['giant radish', 'garden tool']
        )

        self.locations['Gorg Castle'] = Location(
            'The Gorg\'s Castle',
            'A massive castle made of stone. Everything is giant-sized. The Gorg family lives here, claiming to rule the universe.',
            characters=['Ma Gorg', 'Pa Gorg'],
            items=['royal crown replica', 'giant spoon']
        )

        # Outer Space (Human World)
        self.locations['Workshop'] = Location(
            'Doc\'s Workshop',
            'A workshop filled with wonderful inventions and tools. Doc works at his bench while Sprocket watches the Fraggle hole.',
            characters=['Doc', 'Sprocket'],
            items=['tool', 'invention blueprint', 'dog treat']
        )

        self.locations['Outer Space Street'] = Location(
            'Outer Space - The Street',
            'What Uncle Matt calls "Outer Space" - actually just a street in the human world. Everything seems strange and confusing.',
            characters=['Uncle Matt'],
            items=['postcard', 'strange human object']
        )

        self.locations['Outer Space Park'] = Location(
            'Outer Space - The Park',
            'A green park in the human world with trees and benches. Uncle Matt is studying human "rituals" here.',
            items=['acorn', 'park map', 'shiny coin']
        )

    def setup_connections(self):
        """Connect all the locations"""
        # Fraggle Rock connections
        self.locations['Great Hall'].connections = {
            'north': self.locations['Gobo\'s Room'],
            'east': self.locations['Swimming Pool'],
            'west': self.locations['Mokey\'s Garden'],
            'south': self.locations['Boober\'s Nook'],
            'down': self.locations['Doozer Construction'],
            'northeast': self.locations['Trash Heap'],
            'up': self.locations['Workshop']
        }

        self.locations['Gobo\'s Room'].connections = {
            'south': self.locations['Great Hall']
        }

        self.locations['Swimming Pool'].connections = {
            'west': self.locations['Great Hall']
        }

        self.locations['Mokey\'s Garden'].connections = {
            'east': self.locations['Great Hall']
        }

        self.locations['Boober\'s Nook'].connections = {
            'north': self.locations['Great Hall']
        }

        self.locations['Doozer Construction'].connections = {
            'up': self.locations['Great Hall']
        }

        self.locations['Trash Heap'].connections = {
            'southwest': self.locations['Great Hall'],
            'north': self.locations['Gorg Garden']
        }

        self.locations['Gorg Garden'].connections = {
            'south': self.locations['Trash Heap'],
            'north': self.locations['Gorg Castle']
        }

        self.locations['Gorg Castle'].connections = {
            'south': self.locations['Gorg Garden']
        }

        self.locations['Workshop'].connections = {
            'down': self.locations['Great Hall'],
            'out': self.locations['Outer Space Street']
        }

        self.locations['Outer Space Street'].connections = {
            'in': self.locations['Workshop'],
            'east': self.locations['Outer Space Park']
        }

        self.locations['Outer Space Park'].connections = {
            'west': self.locations['Outer Space Street']
        }

    def display_welcome(self):
        """Display welcome message"""
        print("\n" + "="*60)
        print("  WELCOME TO FRAGGLE ROCK!")
        print("  Dance your cares away, worry's for another day...")
        print("="*60)
        print("\nExplore the magical world of Fraggle Rock!")
        print("Visit the caves, the Gorg's castle, Doc's workshop,")
        print("and even Outer Space with Uncle Traveling Matt!\n")

    def choose_character(self):
        """Let player choose their character"""
        print("\nChoose your Fraggle:")
        print("1. Gobo - The brave explorer")
        print("2. Red - The energetic athlete")
        print("3. Mokey - The artistic dreamer")
        print("4. Wembley - The friendly helper")
        print("5. Boober - The cautious cook")

        while True:
            choice = input("\nEnter your choice (1-5): ").strip()
            if choice == '1':
                self.player = self.characters['Gobo']
                break
            elif choice == '2':
                self.player = self.characters['Red']
                break
            elif choice == '3':
                self.player = self.characters['Mokey']
                break
            elif choice == '4':
                self.player = self.characters['Wembley']
                break
            elif choice == '5':
                self.player = self.characters['Boober']
                break
            else:
                print("Invalid choice. Please enter 1-5.")

        print(f"\nYou are now playing as {self.player.name}!")
        print(f"{self.player.description}")
        print(f"Personality: {self.player.personality}\n")

        # Start in the Great Hall
        self.current_location = self.locations['Great Hall']

    def display_location(self):
        """Display current location information"""
        loc = self.current_location
        print("\n" + "="*60)
        print(f"📍 {loc.name}")
        print("="*60)
        print(loc.description)

        if not loc.visited:
            loc.visited = True
            print("\n✨ (First time visiting!)")

        if loc.characters:
            print(f"\n👥 Characters here: {', '.join(loc.characters)}")

        if loc.items:
            print(f"\n🎁 Items you can see: {', '.join(loc.items)}")

        if loc.connections:
            exits = ', '.join(loc.connections.keys())
            print(f"\n🚪 Exits: {exits}")

    def display_help(self):
        """Display available commands"""
        print("\n" + "="*60)
        print("COMMANDS")
        print("="*60)
        print("  go [direction]  - Move in a direction (north, south, east, west, up, down)")
        print("  look           - Look around the current location")
        print("  take [item]    - Pick up an item")
        print("  inventory      - Check your inventory")
        print("  talk [character] - Talk to a character")
        print("  help           - Show this help message")
        print("  quit           - Exit the game")

    def handle_go(self, direction):
        """Handle movement command"""
        direction = direction.lower().strip()

        if direction in self.current_location.connections:
            self.current_location = self.current_location.connections[direction]
            print(f"\n🚶 You travel {direction}...")
            self.display_location()
        else:
            print(f"\n❌ You can't go {direction} from here.")

    def handle_take(self, item):
        """Handle taking an item"""
        item = item.lower().strip()

        # Check if item is in the location
        matching_items = [i for i in self.current_location.items if i.lower() == item]

        if matching_items:
            actual_item = matching_items[0]
            self.current_location.items.remove(actual_item)
            self.player.add_item(actual_item)
            print(f"\n✅ You took the {actual_item}!")
        else:
            print(f"\n❌ There's no {item} here.")

    def handle_inventory(self):
        """Display player inventory"""
        print("\n" + "="*60)
        print(f"🎒 {self.player.name}'s Inventory")
        print("="*60)
        if self.player.inventory:
            for item in self.player.inventory:
                print(f"  • {item}")
        else:
            print("  (empty)")

    def handle_talk(self, character_name):
        """Handle talking to characters"""
        character_name = character_name.strip()

        # Check if character is in current location
        if character_name not in self.current_location.characters:
            print(f"\n❌ {character_name} is not here.")
            return

        # Get the character
        char = self.characters.get(character_name)
        if not char:
            print(f"\n❌ Unknown character: {character_name}")
            return

        print(f"\n💬 You talk to {char.name}...")

        # Character-specific dialogue
        dialogues = {
            'Gobo': [
                "I just got a postcard from Uncle Matt! He says Outer Space is very strange.",
                "Want to go on an adventure? There's so much to explore!",
                "The Gorgs are scary, but their radishes are delicious!"
            ],
            'Red': [
                "Race you to the swimming pool!",
                "I'm the fastest Fraggle in all of Fraggle Rock!",
                "Wanna see me do a triple somersault?"
            ],
            'Mokey': [
                "Isn't the beauty of the caves just wonderful?",
                "I've been painting the rock formations. They speak to me.",
                "Sometimes I visit the Trash Heap for wisdom."
            ],
            'Wembley': [
                "I can't decide whether to explore or stay here... what do you think?",
                "The Trash Heap needs my help sometimes. It's a good job!",
                "Gobo's my best friend! Well, you're all my best friends!"
            ],
            'Boober': [
                "Did you wash your hands? The caves are full of germs!",
                "I'm making radish stew. It's the only safe thing to eat.",
                "Adventure? No thank you. It's dangerous out there!"
            ],
            'Uncle Matt': [
                "Greetings from Outer Space, dear nephew... er, fellow Fraggle!",
                "The Silly Creatures here do the strangest things!",
                "I must document everything for my postcards!"
            ],
            'Junior Gorg': [
                "Me catch Fwaggle! Me king of the universe!",
                "Mama! Papa! There's a Fwaggle here!",
                "Want to play? But no tricks!"
            ],
            'Ma Gorg': [
                "Hello, little Fraggle. Don't eat all our radishes now.",
                "Junior needs playmates, even if they are Fraggles.",
                "The garden must be tended with love."
            ],
            'Pa Gorg': [
                "I am the King of the Universe! But I'm a fair king.",
                "Those Fraggles are always stealing our radishes.",
                "The crown is heavy, but someone must wear it."
            ],
            'Doc': [
                "Hmm, interesting... Sprocket, did you see something?",
                "I'm working on a new invention. Hand me that wrench?",
                "There's something magical about this old workshop."
            ],
            'Sprocket': [
                "Woof! Woof! (Sprocket wags his tail excitedly)",
                "Arf! (Sprocket points at the Fraggle hole)",
                "Bark bark! (Sprocket seems to understand you)"
            ],
            'Marjory': [
                "The Trash Heap has spoken! What is your question, Fraggle?",
                "All life is connected, from Fraggle to Gorg to Doozer.",
                "Wisdom comes from unexpected places... like garbage!"
            ]
        }

        char_dialogues = dialogues.get(character_name, ["Hello there!"])
        print(f"   \"{random.choice(char_dialogues)}\"")

    def process_command(self, command):
        """Process player commands"""
        command = command.strip().lower()

        if not command:
            return

        parts = command.split(maxsplit=1)
        action = parts[0]

        if action in ['quit', 'exit', 'q']:
            print("\n👋 Thanks for playing! Dance your cares away!")
            self.game_over = True

        elif action == 'help':
            self.display_help()

        elif action == 'look':
            self.display_location()

        elif action == 'go':
            if len(parts) > 1:
                self.handle_go(parts[1])
            else:
                print("\n❌ Go where? (e.g., 'go north')")

        elif action == 'take':
            if len(parts) > 1:
                self.handle_take(parts[1])
            else:
                print("\n❌ Take what?")

        elif action in ['inventory', 'inv', 'i']:
            self.handle_inventory()

        elif action == 'talk':
            if len(parts) > 1:
                self.handle_talk(parts[1])
            else:
                print("\n❌ Talk to whom?")

        else:
            print(f"\n❌ Unknown command: {action}")
            print("Type 'help' for available commands.")

    def run(self):
        """Main game loop"""
        self.display_welcome()
        self.choose_character()
        self.display_location()
        self.display_help()

        while not self.game_over:
            try:
                command = input("\n> ").strip()
                self.process_command(command)
            except KeyboardInterrupt:
                print("\n\n👋 Thanks for playing!")
                break
            except EOFError:
                break

def main():
    """Entry point"""
    game = FraggleRockGame()
    game.run()

if __name__ == "__main__":
    main()

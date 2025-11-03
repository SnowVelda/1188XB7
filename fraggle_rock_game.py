#!/usr/bin/env python3
"""
Fraggle Rock Exploration Game
Explore the magical world of Fraggle Rock with all your favorite characters!
"""

import random
import sys
from enum import Enum

class Mood(Enum):
    """NPC mood states"""
    HAPPY = "happy"
    NEUTRAL = "neutral"
    SAD = "sad"
    EXCITED = "excited"
    WORRIED = "worried"
    ANGRY = "angry"

class Quest:
    """Represents a quest given by an NPC"""
    def __init__(self, quest_id, description, required_item=None, target_location=None, reward=None):
        self.quest_id = quest_id
        self.description = description
        self.required_item = required_item
        self.target_location = target_location
        self.reward = reward
        self.completed = False
        self.active = False

class Character:
    """Represents a character in the game with AI capabilities"""
    def __init__(self, name, description, personality, is_npc=True):
        self.name = name
        self.description = description
        self.personality = personality
        self.inventory = []
        self.is_npc = is_npc
        
        # AI attributes
        self.mood = Mood.NEUTRAL
        self.memory = {}  # Stores interactions with player
        self.preferred_locations = []  # Locations this character likes to visit
        self.current_location = None
        self.movement_chance = 0.3  # Probability of moving each turn
        self.quests = []  # Quests this character can give
        self.dialogue_context = {}  # Context for smart dialogue
        self.relationship_level = 0  # How much they like the player (-10 to 10)

    def add_item(self, item):
        self.inventory.append(item)

    def has_item(self, item):
        return item in self.inventory
    
    def set_mood(self, mood):
        """Change the character's mood"""
        self.mood = mood
    
    def remember(self, key, value):
        """Store a memory about interactions"""
        self.memory[key] = value
    
    def recall(self, key):
        """Retrieve a memory"""
        return self.memory.get(key, None)
    
    def add_quest(self, quest):
        """Add a quest this character can give"""
        self.quests.append(quest)
    
    def get_available_quest(self):
        """Get a quest that hasn't been completed or activated"""
        for quest in self.quests:
            if not quest.completed and not quest.active:
                return quest
        return None
    
    def improve_relationship(self, amount=1):
        """Improve relationship with player"""
        self.relationship_level = min(10, self.relationship_level + amount)
    
    def worsen_relationship(self, amount=1):
        """Worsen relationship with player"""
        self.relationship_level = max(-10, self.relationship_level - amount)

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
    
    def add_character(self, character_name):
        """Add a character to this location"""
        if character_name not in self.characters:
            self.characters.append(character_name)
    
    def remove_character(self, character_name):
        """Remove a character from this location"""
        if character_name in self.characters:
            self.characters.remove(character_name)

class NPCAIManager:
    """Manages AI behavior for all NPCs"""
    def __init__(self, game):
        self.game = game
        self.turn_count = 0
    
    def update_all_npcs(self):
        """Update all NPC behaviors (called each turn)"""
        self.turn_count += 1
        
        for char_name, character in self.game.characters.items():
            if character.is_npc and character.current_location:
                # Randomly move NPCs based on their personality
                if random.random() < character.movement_chance:
                    self.move_npc(character)
                
                # Update mood based on location and events
                self.update_mood(character)
    
    def move_npc(self, character):
        """Move an NPC to a new location based on their preferences"""
        current_loc = character.current_location
        
        if not current_loc or not current_loc.connections:
            return
        
        # Prefer moving to preferred locations
        possible_moves = list(current_loc.connections.values())
        
        if character.preferred_locations:
            preferred_moves = [loc for loc in possible_moves 
                             if loc.name in character.preferred_locations]
            if preferred_moves and random.random() < 0.7:
                possible_moves = preferred_moves
        
        if possible_moves:
            new_location = random.choice(possible_moves)
            
            # Remove from old location
            current_loc.remove_character(character.name)
            
            # Add to new location
            new_location.add_character(character.name)
            character.current_location = new_location
            
            # Notify player if they're in either location
            if self.game.current_location == current_loc:
                print(f"\n🚶 {character.name} leaves, heading towards {new_location.name}.")
            elif self.game.current_location == new_location:
                print(f"\n🚶 {character.name} arrives from {current_loc.name}.")
    
    def update_mood(self, character):
        """Update NPC mood based on context"""
        # Personality-based mood tendencies
        if 'worried' in character.personality.lower() or 'cautious' in character.personality.lower():
            if random.random() < 0.3:
                character.set_mood(Mood.WORRIED)
        elif 'energetic' in character.personality.lower() or 'competitive' in character.personality.lower():
            if random.random() < 0.4:
                character.set_mood(Mood.EXCITED)
        elif 'peaceful' in character.personality.lower() or 'artistic' in character.personality.lower():
            if random.random() < 0.5:
                character.set_mood(Mood.HAPPY)
        
        # Location-based mood changes
        if character.current_location:
            if 'Garden' in character.current_location.name:
                if random.random() < 0.3:
                    character.set_mood(Mood.HAPPY)
            elif 'Gorg' in character.current_location.name and 'Gorg' not in character.name:
                if random.random() < 0.4:
                    character.set_mood(Mood.WORRIED)
    
    def get_context_aware_dialogue(self, character, player):
        """Generate context-aware dialogue based on game state"""
        dialogues = []
        
        # Check player inventory for relevant items
        if player.inventory:
            if 'radish' in [item.lower() for item in player.inventory]:
                if 'Boober' in character.name:
                    dialogues.append("Oh! You have a radish! Perfect for my stew!")
                elif 'Gorg' in character.name:
                    dialogues.append("Hey! That's MY radish!")
        
        # Check relationship level
        if character.relationship_level > 5:
            dialogues.append(f"You're one of my best friends, {player.name}!")
        elif character.relationship_level < -5:
            dialogues.append("I'm not sure I want to talk to you right now.")
        
        # Check for active quests
        active_quests = [q for q in character.quests if q.active and not q.completed]
        if active_quests:
            quest = active_quests[0]
            if quest.required_item and player.has_item(quest.required_item):
                dialogues.append(f"Oh! You found the {quest.required_item}! Thank you so much!")
            else:
                dialogues.append(f"Have you found {quest.required_item} yet? I really need it!")
        
        # Mood-based dialogue
        if character.mood == Mood.HAPPY:
            dialogues.append("What a wonderful day in Fraggle Rock!")
        elif character.mood == Mood.WORRIED:
            dialogues.append("I'm feeling a bit anxious today...")
        elif character.mood == Mood.EXCITED:
            dialogues.append("I'm so excited! There's so much to do!")
        
        return dialogues

class FraggleRockGame:
    """Main game class"""

    def __init__(self):
        self.player = None
        self.current_location = None
        self.locations = {}
        self.characters = {}
        self.game_over = False
        self.ai_manager = None
        self.active_quests = []
        self.initialize_game()

    def initialize_game(self):
        """Set up all characters, locations, and connections"""
        self.create_characters()
        self.create_locations()
        self.setup_connections()
        self.setup_npc_ai()
        self.setup_quests()

    def create_characters(self):
        """Create all the Fraggle Rock characters"""
        # Main Fraggles (playable - not NPCs when selected)
        self.characters['Gobo'] = Character(
            'Gobo Fraggle',
            'An adventurous explorer who loves Uncle Matt\'s postcards',
            'brave and curious',
            is_npc=True
        )
        self.characters['Red'] = Character(
            'Red Fraggle',
            'An energetic and athletic Fraggle who loves to swim and compete',
            'competitive and energetic',
            is_npc=True
        )
        self.characters['Mokey'] = Character(
            'Mokey Fraggle',
            'An artistic and gentle Fraggle who loves nature and painting',
            'artistic and peaceful',
            is_npc=True
        )
        self.characters['Wembley'] = Character(
            'Wembley Fraggle',
            'An indecisive but loyal friend who works for the Trash Heap',
            'indecisive but friendly',
            is_npc=True
        )
        self.characters['Boober'] = Character(
            'Boober Fraggle',
            'A cautious Fraggle who loves cooking and doing laundry',
            'cautious and worried',
            is_npc=True
        )

        # Other characters
        self.characters['Uncle Matt'] = Character(
            'Uncle Traveling Matt',
            'Gobo\'s uncle exploring Outer Space (the human world)',
            'adventurous and confused by humans',
            is_npc=True
        )
        self.characters['Junior Gorg'] = Character(
            'Junior Gorg',
            'The son of the Gorg King and Queen, thinks he owns the universe',
            'proud but lonely',
            is_npc=True
        )
        self.characters['Ma Gorg'] = Character(
            'Ma Gorg',
            'The Queen of the Universe, Junior\'s mother',
            'regal and caring',
            is_npc=True
        )
        self.characters['Pa Gorg'] = Character(
            'Pa Gorg',
            'The King of the Universe, Junior\'s father',
            'kingly and protective',
            is_npc=True
        )
        self.characters['Doc'] = Character(
            'Doc',
            'The inventor who lives in the workshop above Fraggle Rock',
            'kind and inventive',
            is_npc=True
        )
        self.characters['Sprocket'] = Character(
            'Sprocket',
            'Doc\'s dog who is aware of the Fraggles',
            'curious and loyal',
            is_npc=True
        )
        self.characters['Marjory'] = Character(
            'Marjory the Trash Heap',
            'The all-knowing oracle made of trash',
            'wise and all-knowing',
            is_npc=True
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
    
    def setup_npc_ai(self):
        """Initialize NPC AI system and set up character preferences"""
        self.ai_manager = NPCAIManager(self)
        
        # Set up preferred locations for each character
        self.characters['Gobo'].preferred_locations = ['The Great Hall', 'Gobo\'s Room', 'Doc\'s Workshop']
        self.characters['Gobo'].movement_chance = 0.4
        
        self.characters['Red'].preferred_locations = ['The Fraggle Rock Swimming Pool', 'The Great Hall']
        self.characters['Red'].movement_chance = 0.5  # Red moves around a lot
        
        self.characters['Mokey'].preferred_locations = ['Mokey\'s Garden Cave', 'Marjory the Trash Heap']
        self.characters['Mokey'].movement_chance = 0.2  # Mokey is more stationary
        
        self.characters['Wembley'].preferred_locations = ['The Great Hall', 'Marjory the Trash Heap']
        self.characters['Wembley'].movement_chance = 0.3
        
        self.characters['Boober'].preferred_locations = ['Boober\'s Nook', 'The Great Hall']
        self.characters['Boober'].movement_chance = 0.15  # Boober rarely leaves his nook
        
        self.characters['Uncle Matt'].preferred_locations = ['Outer Space - The Street', 'Outer Space - The Park']
        self.characters['Uncle Matt'].movement_chance = 0.4
        
        self.characters['Junior Gorg'].preferred_locations = ['The Gorg\'s Garden', 'The Gorg\'s Castle']
        self.characters['Junior Gorg'].movement_chance = 0.3
        
        self.characters['Ma Gorg'].preferred_locations = ['The Gorg\'s Castle', 'The Gorg\'s Garden']
        self.characters['Ma Gorg'].movement_chance = 0.2
        
        self.characters['Pa Gorg'].preferred_locations = ['The Gorg\'s Castle', 'The Gorg\'s Garden']
        self.characters['Pa Gorg'].movement_chance = 0.2
        
        self.characters['Doc'].preferred_locations = ['Doc\'s Workshop']
        self.characters['Doc'].movement_chance = 0.1  # Doc rarely leaves
        
        self.characters['Sprocket'].preferred_locations = ['Doc\'s Workshop']
        self.characters['Sprocket'].movement_chance = 0.1
        
        self.characters['Marjory'].preferred_locations = ['Marjory the Trash Heap']
        self.characters['Marjory'].movement_chance = 0.0  # Marjory never moves
        
        # Assign initial locations to NPCs
        for char_name in self.characters:
            character = self.characters[char_name]
            # Find the location where this character starts
            for loc_name, location in self.locations.items():
                if char_name in location.characters:
                    character.current_location = location
                    break
    
    def setup_quests(self):
        """Set up quests that NPCs can give"""
        # Gobo's quest
        gobo_quest = Quest(
            'gobo_postcard',
            'Find Uncle Matt\'s lost postcard',
            required_item='postcard',
            reward='explorer map'
        )
        self.characters['Gobo'].add_quest(gobo_quest)
        
        # Red's quest
        red_quest = Quest(
            'red_race',
            'Bring Red her swimming goggles',
            required_item='swimming goggles',
            reward='trophy'
        )
        self.characters['Red'].add_quest(red_quest)
        
        # Mokey's quest
        mokey_quest = Quest(
            'mokey_art',
            'Find a flower for Mokey\'s painting',
            required_item='flower',
            reward='meditation stone'
        )
        self.characters['Mokey'].add_quest(mokey_quest)
        
        # Boober's quest
        boober_quest = Quest(
            'boober_cooking',
            'Bring Boober a radish for his stew',
            required_item='radish',
            reward='soup ladle'
        )
        self.characters['Boober'].add_quest(boober_quest)
        
        # Wembley's quest
        wembley_quest = Quest(
            'wembley_help',
            'Help Wembley decide by bringing him a music stone',
            required_item='music stone',
            reward='Doozer stick'
        )
        self.characters['Wembley'].add_quest(wembley_quest)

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
        print("  give [item] [character] - Give an item to a character")
        print("  inventory      - Check your inventory")
        print("  talk [character] - Talk to a character")
        print("  quest [character] - Ask about or accept a quest")
        print("  quests         - View your active quests")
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
        """Handle talking to characters with AI-driven dialogue"""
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
        
        # Show mood indicator
        mood_emoji = {
            Mood.HAPPY: "😊",
            Mood.NEUTRAL: "😐",
            Mood.SAD: "😢",
            Mood.EXCITED: "🤩",
            Mood.WORRIED: "😰",
            Mood.ANGRY: "😠"
        }
        print(f"   [{mood_emoji.get(char.mood, '😐')} {char.mood.value}]")

        # Get context-aware dialogue first
        context_dialogues = self.ai_manager.get_context_aware_dialogue(char, self.player)
        
        # Base character-specific dialogue
        base_dialogues = {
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

        # Prefer context-aware dialogue, fall back to base dialogue
        if context_dialogues:
            dialogue = random.choice(context_dialogues)
        else:
            char_dialogues = base_dialogues.get(character_name, ["Hello there!"])
            dialogue = random.choice(char_dialogues)
        
        print(f"   \"{dialogue}\"")
        
        # Check for available quests
        available_quest = char.get_available_quest()
        if available_quest and not available_quest.active:
            print(f"\n   💡 {char.name} seems to need help with something...")
            print(f"   Type 'quest {character_name}' to hear about it.")
        
        # Improve relationship slightly when talking
        char.improve_relationship(1)
        
        # Remember this interaction
        char.remember('last_talked', self.ai_manager.turn_count)

    def handle_quest(self, character_name):
        """Handle quest interactions"""
        character_name = character_name.strip()
        
        # Check if character is in current location
        if character_name not in self.current_location.characters:
            print(f"\n❌ {character_name} is not here.")
            return
        
        char = self.characters.get(character_name)
        if not char:
            print(f"\n❌ Unknown character: {character_name}")
            return
        
        # Get available quest
        quest = char.get_available_quest()
        if not quest:
            print(f"\n{char.name} doesn't have any quests for you right now.")
            return
        
        if not quest.active:
            print(f"\n📜 Quest from {char.name}:")
            print(f"   {quest.description}")
            if quest.required_item:
                print(f"   Required: {quest.required_item}")
            if quest.reward:
                print(f"   Reward: {quest.reward}")
            
            accept = input("\n   Accept this quest? (yes/no): ").strip().lower()
            if accept in ['yes', 'y']:
                quest.active = True
                self.active_quests.append(quest)
                print(f"\n✅ Quest accepted! Check 'quests' to see your active quests.")
                char.improve_relationship(2)
        else:
            # Quest is already active, check progress
            if quest.required_item and self.player.has_item(quest.required_item):
                print(f"\n✨ You have the {quest.required_item}!")
                print(f"   Type 'give {quest.required_item} {character_name}' to complete the quest.")
            else:
                print(f"\n📜 Active quest: {quest.description}")
                print(f"   You still need to find: {quest.required_item}")
    
    def handle_give(self, args):
        """Handle giving items to characters"""
        parts = args.split(maxsplit=1)
        if len(parts) < 2:
            print("\n❌ Usage: give [item] [character]")
            return
        
        item_name = parts[0].strip()
        character_name = parts[1].strip()
        
        # Check if character is here
        if character_name not in self.current_location.characters:
            print(f"\n❌ {character_name} is not here.")
            return
        
        # Check if player has the item
        if not self.player.has_item(item_name):
            print(f"\n❌ You don't have a {item_name}.")
            return
        
        char = self.characters.get(character_name)
        if not char:
            print(f"\n❌ Unknown character: {character_name}")
            return
        
        # Check if this completes a quest
        quest_completed = False
        for quest in char.quests:
            if quest.active and not quest.completed and quest.required_item == item_name:
                # Complete the quest!
                self.player.inventory.remove(item_name)
                quest.completed = True
                quest.active = False
                if quest in self.active_quests:
                    self.active_quests.remove(quest)
                
                print(f"\n🎉 Quest completed! {char.name} is very grateful!")
                
                if quest.reward:
                    self.player.add_item(quest.reward)
                    print(f"   You received: {quest.reward}")
                
                char.improve_relationship(5)
                char.set_mood(Mood.HAPPY)
                quest_completed = True
                break
        
        if not quest_completed:
            # Just a regular gift
            self.player.inventory.remove(item_name)
            char.add_item(item_name)
            print(f"\n✅ You gave {item_name} to {char.name}.")
            char.improve_relationship(2)
    
    def handle_view_quests(self):
        """Display active quests"""
        print("\n" + "="*60)
        print("📜 ACTIVE QUESTS")
        print("="*60)
        if self.active_quests:
            for quest in self.active_quests:
                if not quest.completed:
                    print(f"\n  • {quest.description}")
                    if quest.required_item:
                        has_item = "✅" if self.player.has_item(quest.required_item) else "❌"
                        print(f"    {has_item} Required: {quest.required_item}")
        else:
            print("  No active quests.")
            print("  Talk to characters and ask about quests!")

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

        elif action == 'give':
            if len(parts) > 1:
                self.handle_give(parts[1])
            else:
                print("\n❌ Usage: give [item] [character]")

        elif action in ['inventory', 'inv', 'i']:
            self.handle_inventory()

        elif action == 'talk':
            if len(parts) > 1:
                self.handle_talk(parts[1])
            else:
                print("\n❌ Talk to whom?")

        elif action == 'quest':
            if len(parts) > 1:
                self.handle_quest(parts[1])
            else:
                print("\n❌ Ask whom about a quest?")

        elif action == 'quests':
            self.handle_view_quests()

        else:
            print(f"\n❌ Unknown command: {action}")
            print("Type 'help' for available commands.")
        
        # Update NPCs after each command
        if self.ai_manager:
            self.ai_manager.update_all_npcs()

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

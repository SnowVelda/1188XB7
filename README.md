# Fraggle Rock Game - AI & NPC Enhanced

A text-based adventure game set in the magical world of Fraggle Rock, now featuring advanced AI and NPC systems!

## Features

### Core Gameplay
- Explore iconic locations from Fraggle Rock
- Play as your favorite Fraggle character (Gobo, Red, Mokey, Wembley, or Boober)
- Interact with beloved characters from the show
- Collect items and complete quests

### AI & NPC Systems

#### 🤖 Autonomous NPC Behavior
- **Dynamic Movement**: NPCs move between locations based on their personality and preferences
- **Personality-Driven**: Each character has unique movement patterns and favorite locations
  - Red moves frequently (athletic and energetic)
  - Boober rarely leaves his nook (cautious and worried)
  - Marjory never moves (she's a trash heap!)

#### 💭 Mood System
- NPCs have dynamic moods that affect their behavior and dialogue
- Moods: Happy, Neutral, Sad, Excited, Worried, Angry
- Moods change based on:
  - Character personality
  - Current location
  - Interactions with the player
  - Game events

#### 💬 Context-Aware Dialogue
- NPCs respond intelligently based on:
  - Player's inventory
  - Current location
  - Relationship level
  - Active quests
  - Character mood
- No more repetitive conversations!

#### 📜 Quest System
- NPCs can give quests to the player
- Track multiple active quests
- Complete quests by finding items and giving them to NPCs
- Earn rewards and improve relationships
- Available quests:
  - Gobo: Find Uncle Matt's lost postcard
  - Red: Bring swimming goggles
  - Mokey: Find a flower for painting
  - Boober: Bring a radish for stew
  - Wembley: Bring a music stone

#### 🤝 Relationship System
- Build relationships with NPCs through interactions
- Relationship levels range from -10 (hostile) to +10 (best friends)
- Improve relationships by:
  - Talking to characters
  - Completing quests
  - Giving gifts
- Better relationships unlock better dialogue

#### 🧠 Memory System
- NPCs remember past interactions with the player
- Characters recall when you last talked to them
- Memory affects future conversations

## How to Play

### Installation
```bash
python3 fraggle_rock_game.py
```

### Commands
- `go [direction]` - Move in a direction (north, south, east, west, up, down)
- `look` - Look around the current location
- `take [item]` - Pick up an item
- `give [item] [character]` - Give an item to a character
- `inventory` - Check your inventory
- `talk [character]` - Talk to a character (see their mood!)
- `quest [character]` - Ask about or accept a quest
- `quests` - View your active quests
- `help` - Show available commands
- `quit` - Exit the game

### Tips
- Talk to NPCs to learn about available quests
- NPCs move around, so explore to find them
- Pay attention to NPC moods - they affect dialogue
- Complete quests to earn rewards and improve relationships
- Some items are needed for quests, so collect everything!

## Testing

Run the AI test suite:
```bash
python3 test_ai.py
```

This validates:
- Character AI attributes
- NPC movement system
- Quest functionality
- Mood system
- Memory system
- Relationship tracking
- Context-aware dialogue

## Technical Details

### AI Architecture
- **Character Class**: Extended with AI attributes (mood, memory, quests, relationships)
- **NPCAIManager**: Manages autonomous NPC behavior and updates
- **Quest System**: Tracks quest states and completion
- **Context Engine**: Generates intelligent dialogue based on game state

### NPC Movement
- Each character has preferred locations
- Movement probability varies by personality
- NPCs notify player when entering/leaving visible locations

### Mood System
- Personality-based mood tendencies
- Location-based mood changes
- Event-driven mood updates

## Characters

### Playable Fraggles
- **Gobo** - The brave explorer
- **Red** - The energetic athlete
- **Mokey** - The artistic dreamer
- **Wembley** - The friendly helper
- **Boober** - The cautious cook

### NPCs
- Uncle Traveling Matt
- Junior Gorg, Ma Gorg, Pa Gorg
- Doc and Sprocket
- Marjory the Trash Heap

## Credits

Based on the beloved Jim Henson series "Fraggle Rock"

Enhanced with AI and NPC systems for an immersive interactive experience!
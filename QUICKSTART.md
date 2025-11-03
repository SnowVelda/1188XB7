# Quick Start Guide - Fraggle Rock AI Game

## Installation & Running

### Play the Game
```bash
python3 fraggle_rock_game.py
```

### See AI Demo
```bash
python3 demo_ai.py
```

### Run Tests
```bash
python3 test_ai.py
```

## Quick Tutorial

### 1. Start the Game
Choose your Fraggle character (Gobo, Red, Mokey, Wembley, or Boober)

### 2. Basic Commands
```
look              # See where you are
go north          # Move around
take radish       # Pick up items
inventory         # Check what you have
```

### 3. Interact with NPCs
```
talk Wembley      # Talk to characters (see their mood!)
quest Wembley     # Ask about quests
give radish Boober # Give items to complete quests
quests            # View your active quests
```

### 4. Watch the AI in Action

**NPCs Move Around:**
- Characters walk between locations autonomously
- You'll see messages like: "🚶 Red Fraggle arrives from The Fraggle Rock Swimming Pool"

**NPCs Have Moods:**
- When you talk to them, you'll see: `[😊 happy]` or `[😰 worried]`
- Moods affect what they say!

**Smart Conversations:**
- NPCs notice what you're carrying
- They remember your relationship
- They react to your actions

**Build Relationships:**
- Talk to NPCs to improve relationships
- Complete quests for big relationship boosts
- Better relationships = better dialogue!

## Example Playthrough

```
> look
📍 The Great Hall
The central gathering place of Fraggle Rock...
👥 Characters here: Wembley Fraggle

> talk Wembley
💬 You talk to Wembley Fraggle...
   [😐 neutral]
   "I can't decide whether to explore or stay here..."
   💡 Wembley Fraggle seems to need help with something...
   Type 'quest Wembley' to hear about it.

> quest Wembley
📜 Quest from Wembley Fraggle:
   Help Wembley decide by bringing him a music stone
   Required: music stone
   Reward: Doozer stick
   Accept this quest? (yes/no): yes
✅ Quest accepted!

> take music stone
✅ You took the music stone!

> give music stone Wembley
🎉 Quest completed! Wembley Fraggle is very grateful!
   You received: Doozer stick
```

## Tips for New Players

1. **Explore Everything** - NPCs move around, so explore to find them
2. **Talk Often** - Build relationships through conversation
3. **Complete Quests** - Great rewards and relationship boosts
4. **Watch for Moods** - Happy NPCs are more helpful
5. **Collect Items** - Many are needed for quests

## Available Quests

| Character | Quest | Item Needed | Reward |
|-----------|-------|-------------|--------|
| Gobo | Find Uncle Matt's postcard | postcard | explorer map |
| Red | Bring swimming goggles | swimming goggles | trophy |
| Mokey | Find a flower | flower | meditation stone |
| Boober | Bring a radish | radish | soup ladle |
| Wembley | Bring a music stone | music stone | Doozer stick |

## Key Locations

- **Great Hall** - Central hub, connects to most areas
- **Swimming Pool** - Red's favorite spot
- **Mokey's Garden** - Peaceful and artistic
- **Boober's Nook** - Warm and safe
- **Gorg's Garden** - Dangerous but has radishes!
- **Doc's Workshop** - Gateway to Outer Space
- **Trash Heap** - Seek wisdom from Marjory

## AI Features to Notice

✨ **Autonomous Movement** - NPCs walk around on their own
✨ **Dynamic Moods** - Characters have changing emotions
✨ **Smart Dialogue** - Responses based on game state
✨ **Relationship System** - Build friendships over time
✨ **Quest System** - Meaningful tasks with rewards
✨ **Memory** - NPCs remember your interactions

## Need Help?

- Type `help` in-game for command list
- Read `README.md` for full documentation
- Check `AI_FEATURES.md` for technical details
- Run `demo_ai.py` to see AI features in action

## Have Fun!

Dance your cares away, worry's for another day!
Let the music play, down at Fraggle Rock! 🎵

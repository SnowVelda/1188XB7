#!/usr/bin/env python3
"""
Demo script showcasing AI and NPC features
"""

from fraggle_rock_game import FraggleRockGame, Mood

def demo_ai_features():
    """Demonstrate the AI and NPC features"""
    print("\n" + "="*70)
    print("  FRAGGLE ROCK GAME - AI & NPC FEATURES DEMONSTRATION")
    print("="*70)
    
    game = FraggleRockGame()
    
    # Set up player
    game.player = game.characters['Gobo']
    game.player.is_npc = False
    game.current_location = game.locations['Great Hall']
    
    print("\n🎮 DEMO 1: NPC Autonomous Movement")
    print("-" * 70)
    print("NPCs move around based on their personality and preferences.")
    print("\nInitial locations:")
    for char_name in ['Red', 'Mokey', 'Wembley']:
        char = game.characters[char_name]
        if char.current_location:
            print(f"  • {char_name:10} at {char.current_location.name}")
    
    print("\nSimulating 5 game turns...")
    for turn in range(5):
        game.ai_manager.update_all_npcs()
        print(f"  Turn {turn + 1} complete")
    
    print("\nFinal locations:")
    for char_name in ['Red', 'Mokey', 'Wembley']:
        char = game.characters[char_name]
        if char.current_location:
            print(f"  • {char_name:10} at {char.current_location.name}")
    
    print("\n🎮 DEMO 2: Mood System")
    print("-" * 70)
    print("NPCs have moods that affect their behavior and dialogue.\n")
    
    moods = [
        ('Red', Mood.EXCITED, "Red is always excited and energetic!"),
        ('Boober', Mood.WORRIED, "Boober tends to worry about everything."),
        ('Mokey', Mood.HAPPY, "Mokey finds peace in nature and art.")
    ]
    
    for char_name, mood, description in moods:
        char = game.characters[char_name]
        char.set_mood(mood)
        mood_emoji = {"excited": "🤩", "worried": "😰", "happy": "😊"}
        print(f"  {mood_emoji.get(mood.value, '😐')} {char_name}: {mood.value.upper()}")
        print(f"     {description}")
    
    print("\n🎮 DEMO 3: Quest System")
    print("-" * 70)
    print("NPCs can give quests with rewards!\n")
    
    quest_chars = ['Gobo', 'Red', 'Mokey', 'Boober', 'Wembley']
    for char_name in quest_chars:
        char = game.characters[char_name]
        quest = char.get_available_quest()
        if quest:
            print(f"  📜 {char_name}'s Quest:")
            print(f"     Task: {quest.description}")
            print(f"     Need: {quest.required_item}")
            print(f"     Reward: {quest.reward}\n")
    
    print("🎮 DEMO 4: Context-Aware Dialogue")
    print("-" * 70)
    print("NPCs respond intelligently based on game state.\n")
    
    # Give player a radish
    game.player.add_item('radish')
    print("  Player picks up a radish...\n")
    
    boober = game.characters['Boober']
    context_dialogue = game.ai_manager.get_context_aware_dialogue(boober, game.player)
    
    print(f"  💬 Boober says:")
    if context_dialogue:
        print(f"     \"{context_dialogue[0]}\"")
    print("     (Boober noticed you have a radish!)\n")
    
    print("🎮 DEMO 5: Relationship System")
    print("-" * 70)
    print("Build friendships through interactions!\n")
    
    red = game.characters['Red']
    print(f"  Initial relationship with Red: {red.relationship_level}")
    
    # Simulate interactions
    red.improve_relationship(2)
    print(f"  After talking to Red: {red.relationship_level}")
    
    red.improve_relationship(5)
    print(f"  After completing Red's quest: {red.relationship_level}")
    
    # Get friendship dialogue
    context_dialogue = game.ai_manager.get_context_aware_dialogue(red, game.player)
    if context_dialogue:
        print(f"\n  💬 Red says: \"{context_dialogue[0]}\"")
    
    print("\n🎮 DEMO 6: Memory System")
    print("-" * 70)
    print("NPCs remember your interactions!\n")
    
    wembley = game.characters['Wembley']
    wembley.remember('last_talked', 5)
    wembley.remember('helped_with_decision', True)
    wembley.remember('favorite_topic', 'adventures')
    
    print(f"  Wembley's memories:")
    print(f"    • Last talked on turn: {wembley.recall('last_talked')}")
    print(f"    • Helped with decision: {wembley.recall('helped_with_decision')}")
    print(f"    • Favorite topic: {wembley.recall('favorite_topic')}")
    
    print("\n" + "="*70)
    print("  ✨ AI FEATURES DEMONSTRATION COMPLETE ✨")
    print("="*70)
    print("\n🎯 Key Features Demonstrated:")
    print("  ✓ Autonomous NPC movement with personality-based behavior")
    print("  ✓ Dynamic mood system affecting interactions")
    print("  ✓ Quest system with tracking and rewards")
    print("  ✓ Context-aware dialogue responding to game state")
    print("  ✓ Relationship building through interactions")
    print("  ✓ Memory system for persistent NPC knowledge")
    print("\n🎮 Ready to play? Run: python3 fraggle_rock_game.py")
    print()

if __name__ == "__main__":
    demo_ai_features()

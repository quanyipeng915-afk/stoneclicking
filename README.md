# Stone Clicking Game 🎮

A fun and challenging Python game where you click stones to find the path to the next level within a time limit!

## Game Description

Navigate through 5 increasingly difficult levels by clicking stones. But here's the catch - **all stones look identical!** You must click them to discover which one leads to the next level, which ones give you bonus time, and which are just regular stones. Race against time and hope for lucky clicks!

## Features

- **5 Progressive Levels**: Each level gets more challenging with more stones to choose from
- **Mystery Stones**: All stones look the same - you can't tell them apart until you click!
- **Time Limit**: Start with only 20 seconds - every second counts!
- **Time Diamond Stones**: Hidden among the stones - click one for 5 bonus seconds with a cyan/gold particle explosion!
- **Correct Path Stone**: Find the hidden correct stone to advance to the next level with a green particle burst!
- **Visual Feedback**: Spectacular particle effects reveal what type of stone you clicked
- **Score Tracking**: See how far you can progress

## Installation

1. Make sure you have Python 3.7 or higher installed
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

Or install pygame directly:

```bash
pip install pygame
```

## How to Play

1. Run the game:

```bash
python game.py
```

2. **Objective**: Find and click the correct stone to advance to the next level - but you won't know which one it is until you click!

3. **Stone Types** (all look identical as gray stones):
   - **Correct Stone**: Reveals itself with a GREEN particle explosion - advances you to next level
   - **Time Diamond Stone**: Reveals itself with a CYAN and GOLD particle burst - adds 5 seconds to your timer
   - **Regular Stones**: Nothing happens - keep trying!

4. **Controls**:
   - **Left Mouse Click**: Click on stones
   - **SPACE**: Restart game (when game over or won)
   - **ESC**: Quit game

5. **Tips**:
   - All stones look the same - it's a mystery until you click!
   - Watch your timer! You only start with 20 seconds - time is precious!
   - Click quickly to find time diamonds when running low on time
   - Each level completion gives you 10 bonus seconds
   - More stones appear as levels progress - finding the right one gets harder!
   - Look for the spectacular particle effects to know what you clicked!

## Game Rules

- **Starting Time**: 20 seconds (harder!)
- **Time Bonus per Level**: +10 seconds
- **Time Diamond Bonus**: +5 seconds
- **Total Levels**: 5
- **Win Condition**: Complete all 5 levels before time runs out
- **Lose Condition**: Timer reaches 0

## Game Screen

```
Level: 1/5                                    Time: 20s
        Find the correct stone to advance!
        Some stones have special powers...

[Ground with identical gray stones scattered across - they all look the same!]
```

## Requirements

- Python 3.7+
- pygame 2.5.0+

## Project Structure

```
stoneclicking/
├── game.py              # Main game file
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── .gitignore          # Git ignore file
└── .github/
    └── copilot-instructions.md
```

## Development

The game is built using pygame and follows object-oriented programming principles:

- **Stone Class**: Represents individual clickable stones
- **Game Class**: Manages game state, levels, and rendering
- **Main Loop**: Handles events, updates, and rendering at 60 FPS

## Credits

Created as a fun stone clicking adventure game using Python and pygame.

## License

This project is open source and available for educational purposes.

---

**Enjoy the game and see if you can beat all 5 levels! 🎯**

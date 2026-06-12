# 🎯 Penalty Shootout Game

A fun, interactive command-line penalty shootout game where you compete against the computer in an intense football/soccer penalty shootout!

## 📋 Description

This is a Python-based penalty shootout simulator that brings the excitement of a real penalty shootout to your terminal. Choose your team, participate in a coin toss, and battle the computer in a best-of-5 penalty rounds match. If tied after 5 rounds, the game goes into sudden death!

## 🎮 How to Play

### Game Flow:
1. **Select Team Type** - Choose between International Teams or Club Teams
2. **Enter Team Name** - Pick a team name for your squad
3. **Coin Toss** - Win the toss to decide shooting order
4. **Penalty Rounds** - 5 rounds of alternating shots and saves
5. **Sudden Death** - If tied after 5 rounds, play continues until someone scores and opponent doesn't

### Game Mechanics:
- **Directions**: TL (Top-Left), TR (Top-Right), BL (Bottom-Left), BR (Bottom-Right), C (Center)
- **When Attacking**: Choose where to shoot your penalty kick
- **When Defending**: Choose where to dive to save the shot
- **Scoring**: You score if your shot direction differs from goalkeeper's dive direction
- **Saving**: You save if your dive direction matches opponent's shot direction

## 🌟 Features

✅ **Interactive Gameplay** - Real-time user input for shooting and defending  
✅ **Two Team Types** - 17 International Teams or 23 Club Teams to choose from  
✅ **Coin Toss System** - Fair determination of shooting order  
✅ **Sudden Death** - Overtime rounds if game is tied  
✅ **Early Win Detection** - Game ends when one team has an insurmountable lead  
✅ **Colorized Output** - Beautiful ANSI color-coded terminal output:
   - 🟢 Green for goals, saves, and wins
   - 🔴 Red for misses and losses
   - 🔵 Blue for gameplay information
   - 🟡 Yellow for user prompts
   - 🔵 Cyan for scores
   - 🟣 Magenta for titles and headers  
✅ **Play Again Feature** - Continuously play multiple matches without restarting  
✅ **Match Counter** - Tracks how many matches you've played

## 🚀 Installation & Requirements

### Prerequisites:
- Python 3.6 or higher
- No external libraries required! (Uses only built-in `random` and `time` modules)

### Setup:
1. Clone or download this project
2. Navigate to the project directory
3. Run the game!

## 💻 How to Run

```bash
python main.py
```

Then follow the on-screen prompts to play!

## 📊 Sample Teams

### International Teams:
Portugal, Argentina, Spain, Germany, France, Netherlands, Italy, England, Brazil, Uruguay, Belgium, Croatia, Denmark, Switzerland, Sweden, Mexico, Colombia

### Club Teams:
Real Madrid, Barcelona, Manchester United, Liverpool, Bayern Munich, Juventus, Paris Saint-Germain, Chelsea, Manchester City, AC Milan, Inter Milan, Arsenal, Tottenham Hotspur, Ajax, Porto, Benfica, Atletico Madrid, Borussia Dortmund, RB Leipzig, AS Roma, Napoli, Lazio

## 🎨 Color Scheme

The game uses ANSI color codes for a vibrant terminal experience:
- **Green** (`\033[92m`) - Success (goals, saves, victories)
- **Red** (`\033[91m`) - Failure (misses, goals conceded, defeats)
- **Blue** (`\033[94m`) - Information (directions, gameplay details)
- **Yellow** (`\033[93m`) - Warnings/Prompts (user input requests)
- **Cyan** (`\033[96m`) - Highlights (team selection, scores)
- **Magenta** (`\033[95m`) - Headers (match titles, round numbers)

## 📝 Code Structure

- `intro()` - Displays welcome message and game instructions
- `select_team_type()` - Lets player choose between international or club teams
- `select_team()` - Player enters team name and computer gets random opponent
- `cointoss()` - Simulates coin toss for determining shooting order
- `penalty_shootout()` - Main 5-round penalty shootout logic
- `user_shoot()` - Handles player's penalty kick
- `computer_shoot()` - Handles computer's penalty kick and player's save attempt
- `sudden_death()` - Overtime rounds if game is tied
- `check_early_win()` - Detects if game is already decided
- `play_again()` - Asks if player wants to play another match
- `start()` - Main game loop that ties everything together

## 🤖 Acknowledgments

**AI-Assisted Development**: 
This project utilized AI assistance for:
- **Coloring & Styling** 
- **Bug Fixing & Debugging**

## 🎮 Tips for Better Gameplay

1. **Mix Up Your Directions** - Don't always shoot to the same side
2. **Watch for Patterns** - Try to predict computer patterns
3. **Center Strategy** - The center (C) is common but can be a good surprise shot
4. **Stay Calm** - Sudden death pressure is just about focus
5. **First Advantage** - Going first gives you psychological momentum

## 🐛 Known Limitations

- Colors may not display properly on some older terminals
- Direction choices are limited to 5 options
- Computer AI uses pure random selection (no pattern learning)

## 📄 License
This project is open source and available under the MIT License. 

Feel free to use and modify this project for learning purposes!

---

**Enjoy the game and may your penalty kicks be true! ⚽🎯**

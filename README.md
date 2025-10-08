# 🎰 Blackjack Game

A fully functional Blackjack game built with Python and Tkinter, featuring a graphical user interface with betting, card dealing animations, and classic casino gameplay.

## ✨ Features

- **Full Blackjack Rules**: Hit, Stand, Bust detection, and Blackjack (21) payouts
- **Betting System**: Start with $1000 and place bets each round
- **Quick Chip Buttons**: Easily add $10, $25, $50, or $100 to your bet
- **Dealer AI**: Follows standard casino rules (hits on 16, stands on 17+)
- **Hidden Card**: Classic blackjack experience with dealer's face-down card
- **Smart Ace Handling**: Aces count as 11 or 1 automatically to prevent busts
- **Win/Loss Tracking**: Real-time balance updates
- **Casino-Style Theme**: Green felt table design
- **Animated Dealer Play**: Watch cards being dealt with timing delays

## 🎮 How to Play

1. **Place Your Bet**: Enter an amount or use the chip buttons to add to your bet
2. **Click DEAL**: Cards are dealt to you and the dealer
3. **Make Your Move**:
   - **HIT**: Take another card
   - **STAND**: Keep your current hand and let the dealer play
4. **Win Conditions**:
   - Get closer to 21 than the dealer without going over
   - Dealer busts (goes over 21)
   - Natural Blackjack pays 1.5x your bet!

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher
- Tkinter (usually comes pre-installed with Python)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/blackjack-game.git
cd blackjack-game
```

2. Run the game:
```bash
python blackjack.py
```

That's it! No dependencies to install.

### Verifying Tkinter Installation

If you get an error about Tkinter, install it:

**On Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk
```

**On macOS:**
Tkinter comes with Python - no action needed.

**On Windows:**
Tkinter comes with Python - no action needed.

## 🎯 Game Rules

- **Blackjack**: An Ace and a 10-value card on the first two cards (pays 1.5x)
- **Bust**: Going over 21 (automatic loss)
- **Push**: Tie with dealer (bet returned)
- **Dealer Rules**: Must hit on 16 or below, must stand on 17 or above
- **Ace Values**: Counts as 11, but automatically becomes 1 if needed to prevent bust

## 🏗️ Code Structure

```
blackjack.py
├── Card class       # Represents individual playing cards
├── Deck class       # 52-card deck with shuffle functionality
├── Hand class       # Manages cards in a hand with value calculation
└── BlackjackGUI     # Main game interface and logic
```

## 🛠️ Technologies Used

- **Python 3**: Core programming language
- **Tkinter**: GUI framework for the interface
- **Random**: Card shuffling

## 📝 Future Enhancements

Some ideas for expanding this project:

- [ ] Add split functionality for pairs
- [ ] Implement double down option
- [ ] Add insurance bet when dealer shows Ace
- [ ] Multiple deck shoe (like real casinos)
- [ ] Statistics tracking (hands played, win rate, etc.)
- [ ] Sound effects for card dealing and wins
- [ ] Save/load game state
- [ ] Multiplayer support

## 👨‍💻 Author

- GitHub: [@gatlingun](https://github.com/gatlingun)

## 🎓 Acknowledgments

- Built as a fun afternoon coding project
- Classic casino blackjack rules implementation
- Thanks to the Python and Tkinter communities

---

⭐ If you enjoyed this project or found it helpful, please consider giving it a star!
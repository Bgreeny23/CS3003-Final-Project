# Advanced Blackjack Game (Python)

## Overview
This is a **Blackjack game** built in Python for the CS3003 final project.  
It demonstrates **Object-Oriented Programming (OOP)** concepts such as encapsulation, inheritance, polymorphism, and abstraction.

The game is played in the terminal and includes advanced Blackjack features:
- Betting system with starting balance
- Splitting pairs
- Doubling down
- Dealer AI logic
- Balance tracking across rounds

---

## Features
- **Object-Oriented Design**  
  - `Card`, `Deck`, `Hand`, `Player`, `Dealer`, and `BlackjackGame` classes
  - Encapsulation of card and hand logic
  - Inheritance (`Dealer` extends `Player`)
  - Polymorphism (different `play_turn` behavior for player vs dealer)

- **Game Features**  
  - Place bets before each round  
  - Option to **hit**, **stand**, **double down**, or **split** (when dealt a pair)  
  - Dealer hits until total is at least 17  
  - Balance is tracked across rounds  

---

## How to Run

### Requirements
- Python 3.x

### Steps
1. Download the file `blackjack_advanced.py`.
2. Open a terminal in the file's directory.
3. Run:
   ```bash
   python blackjack_advanced.py
   ```
4. Follow on-screen prompts to play.

---

## Gameplay Instructions
1. Enter your starting balance.
2. Place your bet for the round.
3. You'll be dealt two cards; one dealer card will be hidden.
4. Choose your action:
   - `(h)`it: Take another card.
   - `(s)`tand: End your turn.
   - `(d)`ouble down: Double your bet, take one more card, and end your turn.
   - `s(p)lit`: If you have a pair, split into two hands (requires matching bet).
5. The dealer will reveal their hand and draw cards until reaching 17 or higher.
6. Win, lose, or push based on final totals.

---

## Example Gameplay
```
Welcome to Advanced Blackjack!
Enter your starting money: 500
Player, you have $500. Enter your bet: 50

Dealer's hand: 9 of Clubs, [Hidden]

Player's Hand #1: 8 of Hearts, 8 of Spades (Total: 16)
Choose: (h)it, (s)tand, s(p)lit: p
Hand split successfully.

[Game continues with two separate hands]
```

---

## Project Notes
This project was built as part of the **CS3003 - Programming Languages** course.  
It applies the object-oriented paradigm in Python to create a small, self-contained, and interactive application.

---

## Author
Ben Greenberg

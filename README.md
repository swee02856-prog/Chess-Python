<div align="center">

<img width="638" height="664" alt="Screenshot_4" src="https://github.com/user-attachments/assets/6462b135-9fd8-4deb-8e0c-f349295e80dd" />

## Pygame Chess

**A very barebones simple chess game built in pygame**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-Game-41B4A5?style=for-the-badge)

</div>

# Description

A very basic small chess game built with Python, Pygame and heavily using the ```python-chess``` library. You play as white against an AI opponent on black.

# Why did I make it?

I made it due to the rising number of popularity that chess is gaining this year, after all half my school is playing it instead of playing an actual video game.

# Features

- Click to move pieces by selecting on one, then click on where you want to go
- Move validation or legality with ```python-chess``` module, so illegal moves wont work
- AI opponent that replies with a random move after every turn you make
- Capture system
- "Game Over!" message when the game ends in a draw or checkmate

# Not included

- Castling (king and rook castle)
- Queen promotion or any piece promotion
- descriptive reason on game over

# Requirements

- Python 3.10+
- pygame
- python-chess library


**Install the dependencies:**

```
pip install pygame chess
```

# How to run

**In the project folder or file**

```
python main.py
```

# How to play:

1) Click on any of your White pieces to select it
2) Click on the square you want it to go to
3) If the move is legal, it will proceed and the AI will reply back with its move
4) If the move is illegal, the selection is cancelled and you can select another piece instead

The board is also printed in the terminal incase of a graphical error with pygame

# How to install

- Requirement: Windows 10+ (linux is not supported)

Download the latest exe release from https://github.com/swee02856-prog/Chess-Python/releases/tag/v1

open it to get into the game instantly

# Credits

swee02856-prog or seawee on slack

```python-chess``` module for helping to power 60% of this project

```pygame-ce``` for helping to create the entire graphical interface 

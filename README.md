# Space Defender

A graphical space shooter written in Python for CSC-201 (Project 3). Control a spaceship, shoot incoming aliens, and protect Earth.

## How to play
- Press the **left** and **right arrow keys** to move the ship.
- Press **SPACE** to shoot.
- Each alien you shoot earns **1 point**.
- Reach **20 points** to win.
- You start with **3 lives** and lose one each time an alien hits your ship.
- If an alien escapes off the bottom of the screen, you lose 1 point (the score never goes below zero).

## Features
- Instructions screen with a starry background and a Start button
- Earth background image during gameplay
- Randomly spawning aliens
- Bullet limit of five on screen at a time
- Collision detection between bullets, aliens, and the ship
- Live score and lives display
- Winning and losing screens with the final score

## Project structure
- `space_defender.py` - main game program
- `graphics2.py` - graphics library used to draw the window
- `spaceship.gif`, `alien.gif`, `bullet.gif`, `background.gif` - game images

## How to run
1. Install Python 3.
2. Download or clone this repository.
3. Keep all files in the same folder.
4. Open a terminal in that folder and run:

   python space_defender.py

## What I learned
- Building a real-time game loop
- Handling keyboard input
- Detecting collisions between moving objects
- Tracking score and lives with game state

*Created for CSC-201.*

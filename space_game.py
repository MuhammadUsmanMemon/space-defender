"""
Name: Usman
CSC 201
Project 3 - Space Defender

Control the spaceship using the left and right arrow keys.
Press SPACE to shoot bullets at incoming aliens.
Destroy aliens to earn points.
Reach 20 points to win.
Avoid colliding with aliens.

Bonus:
I added an Earth background and stars on the instructions screen.
The player has three lives and loses a life whenever an alien
hits the spaceship. I also limited the number of bullets to five
at a time and made sure the score does not go below zero.
The game displays a winning or losing screen with the final score.
"""

from graphics2 import *
import random
import time

WINDOW_WIDTH = 612
WINDOW_HEIGHT = 408

SHIP_Y = 350
SHIP_SPEED = 30

ALIEN_SPEED = 2
BULLET_SPEED = 8

STALL_TIME = 0.05
SPAWN_CHANCE = 5

WIN_SCORE = 20
START_LIVES = 3
MAX_BULLETS = 5


def instructions():
    window = GraphWin("Space Defender", 612, 408)
    window.setBackground("black")

    # Stars in the background
    for x, y in [(40, 40), (120, 90), (220, 35), (350, 75),
                 (500, 45), (570, 130), (80, 200), (530, 250),
                 (300, 180), (450, 330), (150, 350)]:
        star = Circle(Point(x, y), 2)
        star.setFill("white")
        star.setOutline("white")
        star.draw(window)

    # Main title
    title = Text(Point(306, 65), "SPACE DEFENDER")
    title.setTextColor("cyan")
    title.setSize(30)
    title.setStyle("bold")
    title.draw(window)

    subtitle = Text(Point(306, 100), "THE EARTH NEEDS YOU!")
    subtitle.setTextColor("white")
    subtitle.setSize(13)
    subtitle.draw(window)

    # Mission panel
    panel = Rectangle(Point(65, 130), Point(547, 220))
    panel.setFill("black")
    panel.setOutline("cyan")
    panel.draw(window)

    mission = Text(Point(306, 150), "YOUR MISSION")
    mission.setTextColor("blue")
    mission.setSize(16)
    mission.setStyle("bold")
    mission.draw(window)

    mission_text = Text(
        Point(306, 185),
        "Destroy the incoming aliens and protect Earth!\n"
        "Reach 20 points to win. You have three lives!"
    )
    mission_text.setTextColor("white")
    mission_text.setSize(11)
    mission_text.draw(window)

    # Controls panel
    controls = Text(Point(306, 250), "HOW TO PLAY")
    controls.setTextColor("blue")
    controls.setSize(15)
    controls.setStyle("bold")
    controls.draw(window)

    control_text = Text(
        Point(306, 285),
        "LEFT ARROW  -  Move left\n"
        "RIGHT ARROW  -  Move right\n"
        "SPACEBAR  -  Shoot bullets"
    )
    control_text.setTextColor("white")
    control_text.setSize(11)
    control_text.draw(window)

    # Start button
    button = Rectangle(Point(220, 330), Point(392, 375))
    button.setFill("#087ca7")
    button.setOutline("#35d9ff")
    button.draw(window)

    start_text = Text(Point(306, 352), "START GAME")
    start_text.setTextColor("white")
    start_text.setSize(16)
    start_text.setStyle("bold")
    start_text.draw(window)

    # Wait for the player to click
    window.getMouse()
    window.close()


def add_alien(window):
    x_position = random.randrange(30, WINDOW_WIDTH - 30)

    alien = Image(Point(x_position, 25), "alien.gif")
    alien.draw(window)

    return alien


def add_bullet(window, ship):
    ship_x = ship.getCenter().getX()

    bullet = Image(Point(ship_x, SHIP_Y - 35), "bullet.gif")
    bullet.draw(window)

    return bullet


def move_ship(ship, key):

    if key == "Left":
        ship.move(-SHIP_SPEED, 0)

    elif key == "Right":
        ship.move(SHIP_SPEED, 0)

    ship_x = ship.getCenter().getX()

    if ship_x < 35:
        ship.move(35 - ship_x, 0)

    elif ship_x > WINDOW_WIDTH - 35:
        ship.move(WINDOW_WIDTH - 35 - ship_x, 0)


def move_aliens(alien_list):
    for alien in alien_list:
        alien.move(0, ALIEN_SPEED)


def move_bullets(bullet_list):
    for bullet in bullet_list:
        bullet.move(0, -BULLET_SPEED)


def collision(object1, object2):
    x1 = object1.getCenter().getX()
    y1 = object1.getCenter().getY()

    x2 = object2.getCenter().getX()
    y2 = object2.getCenter().getY()

    if abs(x1 - x2) < 30 and abs(y1 - y2) < 30:
        return True

    return False


def ending(window, won, score):
    message = Text(Point(306, 165), "")

    if won:
        message.setText("YOU SAVED EARTH!")
        message.setTextColor("cyan")
    else:
        message.setText("GAME OVER!")
        message.setTextColor("red")

    message.setSize(30)
    message.draw(window)

    final_score = Text(Point(306, 220), "Final Score: " + str(score))
    final_score.setTextColor("white")
    final_score.setSize(18)
    final_score.draw(window)

    restart = Text(Point(306, 280), "Close the window to exit")
    restart.setTextColor("yellow")
    restart.setSize(14)
    restart.draw(window)

    while window.isOpen():
        time.sleep(0.1)


def main():
    instructions()

    window = GraphWin("Space Defender", WINDOW_WIDTH, WINDOW_HEIGHT)

    # EARTH BACKGROUND
    background = Image(
        Point(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2),
        "background.gif"
    )
    background.draw(window)

    # SPACESHIP
    ship = Image(Point(WINDOW_WIDTH / 2, SHIP_Y), "spaceship.gif")
    ship.draw(window)

    # SCORE
    score = 0

    score_text = Text(Point(65, 20), "Score: 0")
    score_text.setTextColor("white")
    score_text.setSize(16)
    score_text.draw(window)

    # LIVES
    lives = START_LIVES

    lives_text = Text(Point(540, 20), "Lives: " + str(lives))
    lives_text.setTextColor("white")
    lives_text.setSize(16)
    lives_text.draw(window)

    alien_list = []
    bullet_list = []

    game_over = False
    won = False

    while window.isOpen() and not game_over:

        key = window.checkKey()

        move_ship(ship, key)

        # Shoot with SPACE
        if key == "space":
            if len(bullet_list) < MAX_BULLETS:
                bullet = add_bullet(window, ship)
                bullet_list.append(bullet)

        # Create aliens randomly
        if random.randrange(100) < SPAWN_CHANCE:
            alien = add_alien(window)
            alien_list.append(alien)

        # Move objects
        move_aliens(alien_list)
        move_bullets(bullet_list)

        # Check if an alien hits the spaceship
        for alien in alien_list[:]:
            if collision(alien, ship):

                alien.undraw()
                alien_list.remove(alien)

                lives -= 1
                lives_text.setText("Lives: " + str(lives))

                if lives == 0:
                    game_over = True
                    break

        if game_over:
            break

        # Check bullets hitting aliens
        for bullet in bullet_list[:]:
            for alien in alien_list[:]:

                if collision(bullet, alien):

                    bullet.undraw()
                    alien.undraw()

                    bullet_list.remove(bullet)
                    alien_list.remove(alien)

                    score += 1
                    score_text.setText("Score: " + str(score))

                    break

        # Remove bullets that leave the screen
        for bullet in bullet_list[:]:
            if bullet.getCenter().getY() < 0:
                bullet.undraw()
                bullet_list.remove(bullet)

        # Remove aliens that escape
        for alien in alien_list[:]:
            if alien.getCenter().getY() > WINDOW_HEIGHT:
                alien.undraw()
                alien_list.remove(alien)

                if score > 0:
                    score -= 1

                score_text.setText("Score: " + str(score))

        # Check winning score
        if score >= WIN_SCORE:
            won = True
            game_over = True

        time.sleep(STALL_TIME)

    if window.isOpen():
        ending(window, won, score)


main()
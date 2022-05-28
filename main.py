import pygame
import random
import math
from pygame import mixer

# Intializing Pygame
pygame.init()

# Creating Pygame Display
screen = pygame.display.set_mode((800, 600))

# Title
pygame.display.set_caption("PhaJaJi In Space!")

# Logo
icon = pygame.image.load("PhaJaJi.png")
pygame.display.set_icon(icon)

# Background
background = pygame.image.load("background.jpg")

# Music
mixer.music.load("spacevibe.wav")
mixer.music.play(-1)

# Player
character = pygame.image.load("Player.png")
PlayerX = 370
PlayerY = 480
PlayerXChange = 0
PlayerYChange = 0

# Enemy
EnemyImg = []
EnemyX = []
EnemyY = []
EnemyXChange = []
EnemyYChange = []
numofenemies = 8
for i in range(numofenemies):
    EnemyImg.append(pygame.image.load("Enemy.png"))
    EnemyX.append(random.randint(0,735))
    EnemyY.append(random.randint(50,150))
    EnemyXChange.append(2.5)
    EnemyYChange.append(40)

# Bullet
BulletImg = pygame.image.load("bullet.png")
BulletX = 0
BulletY = 480
BulletXChange = 0
BulletYChange = 3.5
Bulletstate = "ready"

# Score
Scorevalue = 0
font = pygame.font.Font("freesansbold.ttf",50)
textX = 10
textY = 10

# Game Over

woosht = pygame.font.Font("freesansbold.ttf",100)

# Try Again

brush =  pygame.font.Font("freesansbold.ttf",30)

# Functions
def Player(x,y):
    screen.blit(character, (x,y))

def Enemy(x,y,i):
    screen.blit(EnemyImg[i], (x,y))

def FireBullet(x,y):
     global Bulletstate
     Bulletstate = "fire"
     screen.blit(BulletImg, (x+16, y+10))

def isKill(EnemyX,EnemyY,BulletX,BulletY):
    distance = math.sqrt(math.pow(EnemyX-BulletX,2) + (math.pow(EnemyY-BulletY,2)))
    if distance < 28:
        return True
    else:
        return False

def scoreboard(x,y):
    score = font.render("Score : " + str(Scorevalue),True, (255,255,255))
    screen.blit(score, (x,y))
    
def gameover():
    gameovertext = woosht.render("GAME  OVER!",True, (255,255,255))
    screen.blit(gameovertext, (75,250))

def TryAgain():
    tryagain = brush.render("Restart To Start",True, (255,255,255))
    screen.blit(tryagain, (200,375))

# Game
running = True
while running:

    # RGB = Red, Green, Blue
     screen.fill((0, 0, 0))
     screen.blit(background,(0,0))

    # Events
     for event in pygame.event.get():
    
    # Quit 
         if event.type == pygame.QUIT:
             running = False

    # Controls
         # Pressing Keys
         if event.type == pygame.KEYDOWN:
             if event.key == pygame.K_a:
                 PlayerXChange = -5
             if event.key == pygame.K_d:
                 PlayerXChange = 5
             if event.key == pygame.K_LEFT:
                 PlayerXChange = -5
             if event.key == pygame.K_RIGHT:
                 PlayerXChange = 5
             if event.key == pygame.K_j:
                 PlayerXChange = -5
             if event.key == pygame.K_l:
                 PlayerXChange = 5
             if event.key == pygame.K_1:
                 PlayerXChange = -5
             if event.key == pygame.K_3:
                 PlayerXChange = 5
             if event.key == pygame.K_ESCAPE:
                 running = False
             if event.key == pygame.K_F1:
                 Scorevalue += 1000
             if event.key == pygame.K_LALT + pygame.K_F4:
                 running = False
             if event.key == pygame.K_SPACE:
                 if Bulletstate == "ready":
                     BulletX=PlayerX
                     FireBullet(BulletX,BulletY)
                     PewPew = mixer.Sound("Pew Pew.wav")
                     mixer.Sound.play(PewPew)

         #Releasing Keys
         if event.type == pygame.KEYUP:
             if event.key == pygame.K_a:
                 PlayerXChange = 0
             if event.key == pygame.K_d:
                 PlayerXChange = 0
             if event.key == pygame.K_LEFT:
                 PlayerXChange = 0    
             if event.key == pygame.K_RIGHT:
                 PlayerXChange = 0
             if event.key == pygame.K_j:
                 PlayerXChange = 0
             if event.key == pygame.K_l:
                 PlayerXChange = 0
             if event.key == pygame.K_1:
                 PlayerXChange = 0
             if event.key == pygame.K_3:
                 PlayerXChange = 0
             if Scorevalue >= 3000:
                 running = False 

    # Player Movement
     PlayerX += PlayerXChange

    # Boundaries 
     if PlayerX <= 0:
         PlayerX = 0
     elif PlayerX >= 736:
         PlayerX = 736
     else:
         pass 

    # Enemies Movement
     for i in range(numofenemies):
        EnemyX[i] += EnemyXChange[i]
        if EnemyX[i] <= 0:
            EnemyXChange[i] = 2.5
            EnemyY[i] += EnemyYChange[i]
        elif EnemyX[i] >= 736:
            EnemyXChange[i] = -2.5
            EnemyY[i] += EnemyYChange[i]
        if EnemyY[i] > 440:
            for i in range(numofenemies):
                EnemyY[i] += 1200
                gameover()
                TryAgain()
                mixer.quit()
            break
    # Killing Machine
        Kill = isKill(EnemyX[i],EnemyY[i],BulletX,BulletY)
        if Kill:
            BulletY = 480
            Bulletstate = "ready"
            Scorevalue += 1
            EnemyX[i] = random.randint(0,735)
            EnemyY[i] = random.randint(50,150)
            boom = mixer.Sound("OOF.wav")
            mixer.Sound.play(boom)

    # Enemies
        Enemy(EnemyX[i], EnemyY[i], i)
    
    # Multiple Bullets
     if BulletY <= 0:
         BulletY = 480
         Bulletstate = "ready"

    # Bullet Movement
     if Bulletstate == "fire":
        FireBullet(BulletX,BulletY)
        BulletY -= BulletYChange
    # Score
     scoreboard(textX,textY)

    # Player
     Player(PlayerX,PlayerY)

    # Display
     pygame.display.update()

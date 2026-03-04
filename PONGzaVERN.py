import pygame 
import random
from core.settings import Settings

pygame.init()
settings = Settings()
gadget_pair = 1
 

#INITIALS 
wn = pygame.display.set_mode((settings.screen_width, settings.screen_height))
WIDTH=settings.screen_width
HEIGHT=settings.screen_height
radius = settings.ball_radius
pygame.display.set_caption("PONG ZA VERN")
run = True
player_1 = player_2 = 0
direction = [0, 1]
angle = [0, 1, 2]


#colors
BOJA_LOPTE = settings.boja_lopte
BOJA_REKETA = settings.boja_reketa
BOJA_POZADINE = settings.boja_pozadine
BOJA_TEKSTA = settings.boja_teksta

#for the ball

ball_x, ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
ball_vel_x, ball_vel_y = 0.7, 0.7
dummy_ball_x, dummy_ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
dummy_ball_vel_x, dummy_ball_vel_y = 0.7, 0.7

#paddle dimensions
paddle_width=20
paddle_height= 120
left_paddle_y = right_paddle_y = HEIGHT/2 - paddle_height/2
left_paddle_x, right_paddle_x = 100 - paddle_width/2, WIDTH -(100 - paddle_width/2)
second_left_paddle_y = second_right_paddle_y = HEIGHT/2 - paddle_height/2
second_left_paddle_x, second_right_paddle_x = 100 - paddle_width/2, WIDTH -(100 - paddle_width/2)
right_paddle_vel = left_paddle_vel = 0
second_right_paddle_vel = second_left_paddle_vel = 0

#gadgets
left_gadget = right_gadget = 0
left_gadget_remaining = right_gadget_remaining = 5
wait= True
while wait:
        wn.fill(BOJA_POZADINE)
        winning_font = pygame.font.SysFont('callibri', 100)
        endscreen = winning_font.render("PONG za VERN", True, BOJA_REKETA)
        wn.blit(endscreen, (230, 100))
        endscreen = winning_font.render("PRITISNI SPACE ZA START", True, BOJA_LOPTE)
        wn.blit(endscreen, (40, 300))
        pygame.display.update()
        for i in pygame.event.get():
            if i.type == pygame.QUIT:
                run = False
            elif i.type == pygame.KEYDOWN:
                if i.key == pygame.K_SPACE:
                    wait= False
#main loop 
while run:
    wn.fill(BOJA_POZADINE)
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
        elif i.type == pygame.KEYDOWN:
            if i.key == pygame.K_UP:
                right_paddle_vel = -2
                second_right_paddle_vel = -2
            if i.key == pygame.K_DOWN:
                right_paddle_vel = 2
                second_right_paddle_vel = 2
            if i.key == pygame.K_RIGHT and right_gadget_remaining > 0:
                right_gadget = 1 
            if i.key == pygame.K_LEFT and right_gadget_remaining > 0:
                right_gadget = 2
            if i.key == pygame.K_w:
                left_paddle_vel = -2
                second_left_paddle_vel = -2
            if i.key == pygame.K_s:
                left_paddle_vel = 2
                second_left_paddle_vel = 2
            if i.key == pygame.K_d and left_gadget_remaining > 0:
                left_gadget = 1
            if i.key == pygame.K_a and left_gadget_remaining > 0:
                left_gadget = 2
        
        if i.type == pygame.KEYUP:
            second_right_paddle_vel = 0
            right_paddle_vel = 0
            second_left_paddle_vel = 0
            left_paddle_vel = 0
             

    #ball's movement controls
    if ball_y <= 0 + radius or ball_y >= HEIGHT - radius:
        ball_vel_y *= -1
    if dummy_ball_y <= 0 + radius or dummy_ball_y >= HEIGHT - radius:
        dummy_ball_vel_y *= -1
    if ball_x >= WIDTH - radius:
        player_1 += 1
        ball_x, ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
        dummy_ball_x, dummy_ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
        second_left_paddle_y = left_paddle_y
        second_right_paddle_y = right_paddle_y
        dir = random.choice(direction)
        ang = random.choice(angle)
        if dir == 0:
            if ang == 0:
                ball_vel_y, ball_vel_x = -0.7, 0.3
                dummy_ball_vel_y, dummy_ball_vel_x = -0.7, 0.3
            if ang == 1:
                ball_vel_y, ball_vel_x = -0.3, 0.3
                dummy_ball_vel_y, dummy_ball_vel_x = -0.3, 0.3
            if ang == 2:
                ball_vel_y, ball_vel_x = -0.3, 0.7
                dummy_ball_vel_y, dummy_ball_vel_x = -0.3, 0.7

        if dir == 1:
            if ang == 0:
                ball_vel_y, ball_vel_x = 0.7, 0.3
                dummy_ball_vel_y, dummy_ball_vel_x = 0.7, 0.3
            if ang == 1:
                ball_vel_y, ball_vel_x = 0.3, 0.3
                dummy_ball_vel_y, dummy_ball_vel_x = 0.3, 0.3
            if ang == 2:
                ball_vel_y, ball_vel_x = 0.7, 0.7
                dummy_ball_vel_y, dummy_ball_vel_x = 0.3, 0.7
        ball_vel_x *= -1 
        dummy_ball_vel_x *= -1

    if ball_x <= 0 + radius:
        player_2 += 1
        ball_x, ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
        dummy_ball_x, dummy_ball_y = WIDTH/2 - radius, HEIGHT/2 - radius
        second_right_paddle_y = right_paddle_y
        second_left_paddle_y = left_paddle_y
        dir = random.choice(direction)
        ang = random.choice(angle)
        if dir == 0:
            if ang == 0:
                ball_vel_y, ball_vel_x = -0.7, 0.3
                dummy_ball_vel_y, dummy_ball_vel_x = -0.7, 0.3
            if ang == 1:
                ball_vel_y, ball_vel_x = -0.3, 0.3
                dummy_ball_vel_y, dummy_ball_vel_x = -0.3, 0.3
            if ang == 2:
                ball_vel_y, ball_vel_x = -0.3, 0.7
                dummy_ball_vel_y, dummy_ball_vel_x = -0.3, 0.7


        if dir == 1:
            if ang == 0:
                ball_vel_y, ball_vel_x = 0.7, 0.3
                dummy_ball_vel_y, dummy_ball_vel_x = 0.7, 0.3
            if ang == 1:
                ball_vel_y, ball_vel_x = 0.3, 0.3
                dummy_ball_vel_y, dummy_ball_vel_x = 0.3, 0.3
            if ang == 2:
                ball_vel_y, ball_vel_x = 0.7, 0.7
                dummy_ball_vel_y, dummy_ball_vel_x = 0.3, 0.7
        
    #paddle's movement controls
    if left_paddle_y >= HEIGHT - paddle_height:
        left_paddle_y = HEIGHT - paddle_height
    if left_paddle_y <= 0:
        left_paddle_y = 0
    if right_paddle_y >= HEIGHT - paddle_height:
        right_paddle_y = HEIGHT - paddle_height
    if right_paddle_y <= 0:
        right_paddle_y = 0
    
    if second_left_paddle_y >= HEIGHT - paddle_height:
        second_left_paddle_y = HEIGHT - paddle_height
    if second_left_paddle_y <= 0:
        second_left_paddle_y = 0
    if second_right_paddle_y >= HEIGHT - paddle_height:
        second_right_paddle_y = HEIGHT - paddle_height
    if second_right_paddle_y <= 0:
        second_right_paddle_y = 0

    #paddle collisions
    #left paddle
    if second_left_paddle_y == left_paddle_y:
        if left_paddle_x <= ball_x <= left_paddle_x + paddle_width:
            if left_paddle_y <= ball_y <= left_paddle_y + paddle_height:
                ball_x = left_paddle_x + paddle_width
                dummy_ball_x = left_paddle_x + paddle_width
                ball_vel_x *= -1
                dummy_ball_vel_x *= -1

    if second_left_paddle_y != left_paddle_y:
        if left_paddle_x <= ball_x <= left_paddle_x + paddle_width:
            if left_paddle_y <= ball_y <= left_paddle_y + paddle_height:
                ball_x = left_paddle_x + paddle_width
                dummy_ball_x = left_paddle_x + paddle_width
                ball_vel_x *= -1
                dummy_ball_vel_x *= -1

        if second_left_paddle_x <= ball_x <= second_left_paddle_x + paddle_width:
            if second_left_paddle_y <= ball_y <= second_left_paddle_y + paddle_height:
                ball_x = left_paddle_x + paddle_width
                dummy_ball_x = left_paddle_x + paddle_width
                ball_vel_x *= -1
                dummy_ball_vel_x *= -1
    
    #right paddle
    if second_right_paddle_y == right_paddle_y:
        if right_paddle_x <= ball_x <= right_paddle_x + paddle_width:
            if right_paddle_y <= ball_y <= right_paddle_y + paddle_height:
                ball_x = right_paddle_x
                dummy_ball_x = right_paddle_x
                ball_vel_x *= -1
                dummy_ball_vel_x *= -1

    if second_right_paddle_y != right_paddle_y:
        if right_paddle_x <= ball_x <= right_paddle_x + paddle_width:
                if right_paddle_y <= ball_y <= right_paddle_y + paddle_height:
                    ball_x = right_paddle_x
                    dummy_ball_x = right_paddle_x
                    ball_vel_x *= -1
                    dummy_ball_vel_x *= -1
        
        if second_right_paddle_x <= ball_x <= second_right_paddle_x + paddle_width:
            if second_right_paddle_y <= ball_y <= second_right_paddle_y + paddle_height:
                ball_x = right_paddle_x
                dummy_ball_x = right_paddle_x
                ball_vel_x *= -1
                dummy_ball_vel_x *= -1

    #gadgets in action
    if gadget_pair == 1:
        if left_gadget == 1:
            if left_paddle_x <= ball_x <= left_paddle_x + paddle_width:
                if left_paddle_y <= ball_y <= left_paddle_y + paddle_height:
                    ball_x = left_paddle_x + paddle_width
                    ball_vel_x *= -3.5
                    dummy_ball_vel_x *= -3.5
                    left_gadget = 0
                    left_gadget_remaining -= 1
        elif left_gadget == 2:
            left_paddle_y = ball_y
            left_gadget = 0
            left_gadget_remaining -= 1

        if right_gadget == 1:
            if right_paddle_x <= ball_x <= right_paddle_x + paddle_width:
                if right_paddle_y <= ball_y <= right_paddle_y + paddle_height:
                    ball_x = right_paddle_x
                    ball_vel_x *= -3.5
                    dummy_ball_vel_x *= -3.5
                    right_gadget = 0
                    right_gadget_remaining -= 1
        
        elif right_gadget == 2:
            right_paddle_y = ball_y
            right_gadget = 0
            right_gadget_remaining -= 1
  

    #movements
    ball_x += ball_vel_x
    ball_y += ball_vel_y
    dummy_ball_x += dummy_ball_vel_x
    dummy_ball_y += dummy_ball_vel_y
    right_paddle_y += right_paddle_vel
    left_paddle_y += left_paddle_vel
    second_left_paddle_y += second_left_paddle_vel
    second_right_paddle_y += second_right_paddle_vel

    #scoreboard
    font = pygame.font.SysFont('callibri', 32)
    score_1 = font.render("Igrač 1: " + str(player_1), True, BOJA_TEKSTA)
    wn.blit(score_1, (25, 25))
    score_2 = font.render("Igrač 2: " + str(player_2), True, BOJA_TEKSTA)
    wn.blit(score_2, (725, 25))
    gad_left_1 = font.render("Preostalo dodataka: " + str(left_gadget_remaining), True, BOJA_TEKSTA)
    wn.blit(gad_left_1, (25, 65))
    gad_left_2 = font.render("Preostalo dodataka: " + str(right_gadget_remaining), True, BOJA_TEKSTA)
    wn.blit(gad_left_1, (725, 65))


    #OBJECTS      
    pygame.draw.circle(wn, BOJA_LOPTE, (ball_x, ball_y), radius)
    pygame.draw.rect(wn, BOJA_REKETA, pygame.Rect(left_paddle_x, left_paddle_y, paddle_width, paddle_height) )
    pygame.draw.rect(wn, BOJA_REKETA, pygame.Rect(right_paddle_x, right_paddle_y, paddle_width, paddle_height) )

    #dummy ball section
    pygame.draw.circle(wn, BOJA_LOPTE, (dummy_ball_x, dummy_ball_y), radius)

    #second paddles
    pygame.draw.rect(wn, BOJA_REKETA, pygame.Rect(second_left_paddle_x, second_left_paddle_y, paddle_width, paddle_height) )
    pygame.draw.rect(wn, BOJA_REKETA, pygame.Rect(second_right_paddle_x, second_right_paddle_y, paddle_width, paddle_height) )

    #gadget indication
    if left_gadget == 1:
        pygame.draw.circle(wn, BOJA_TEKSTA, (left_paddle_x + 10, left_paddle_y + 10), 4)
    if right_gadget == 1:
        pygame.draw.circle(wn, BOJA_TEKSTA, (right_paddle_x + 10, right_paddle_y + 10), 4)

    #endscreen
    winning_font = pygame.font.SysFont('callibri', 100)
    max_bodovi= settings.max_bodovi
    if player_1 >= max_bodovi:
        wn.fill(BOJA_POZADINE)
        endscreen = winning_font.render("POBJEDIO JE PRVI IGRAČ!", True, BOJA_TEKSTA)
        wn.blit(endscreen, (80, 250))
    
    if player_2 >= max_bodovi:
        wn.fill(BOJA_POZADINE)
        endscreen = winning_font.render("POBJEDIO JE DRUGI IGRAČ!", True, BOJA_TEKSTA)
        wn.blit(endscreen, (20, 250))

    pygame.display.update()


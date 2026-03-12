import pygame
import random
import sys

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Enhanced Car Game")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

car_img = pygame.image.load("car1.png")
obstacle_img = pygame.image.load("rock.png")
road_img = pygame.image.load("road1.jpg")
start_bg_img = pygame.image.load("start.jpg")
game_over_bg_img = pygame.image.load("start.jpg")
fire_img = pygame.image.load("fire.png")  

car_img = pygame.transform.scale(car_img, (55, 110))
obstacle_img = pygame.transform.scale(obstacle_img, (70, 140))
road_img = pygame.transform.scale(road_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
start_bg_img = pygame.transform.scale(start_bg_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
game_over_bg_img = pygame.transform.scale(game_over_bg_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
fire_img = pygame.transform.scale(fire_img, (55 * 2, 110 * 2)) 

pygame.mixer.music.load("background_music.mp3")
pygame.mixer.music.play(-1)

menu_font = pygame.font.Font("Arial.ttf", 72)
game_over_font = pygame.font.Font("Arial.ttf", 72)
small_font = pygame.font.Font(None, 36)

MENU_TEXT_COLOR = (0, 255, 255)
GAME_OVER_TEXT_COLOR = (255, 165, 0)

car_width = car_img.get_width()
car_height = car_img.get_height()
car_speed = 10
obstacle_speed = 10
obstacle_frequency = 900
background_speed = 10

score = 0

speed_increase_interval = 15000

BUTTON_WIDTH = 200
BUTTON_HEIGHT = 50
BUTTON_START_Y = SCREEN_HEIGHT // 2 - 30
BUTTON_EXIT_Y = SCREEN_HEIGHT // 2 + 30

def display_text(text, font, color, x, y):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))

def display_button(text, x, y, width, height, color):
    pygame.draw.rect(screen, color, (x, y, width, height))
    display_text(text, small_font, BLACK, x + 10, y + 10)

def display_score():
    score_text = small_font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

def create_obstacle():
    x = random.randint(0, SCREEN_WIDTH - obstacle_img.get_width())
    y = -obstacle_img.get_height()
    return pygame.Rect(x, y, obstacle_img.get_width(), obstacle_img.get_height())

def move_obstacles(obstacles):
    for obstacle in obstacles:
        obstacle.y += obstacle_speed
        if obstacle.y > SCREEN_HEIGHT:
            obstacles.remove(obstacle)
            global score
            score += 1

def check_collision(car_rect, obstacles):
    for obstacle in obstacles:
        if car_rect.colliderect(obstacle):
            
            fire_x = car_rect.x - (fire_img.get_width() - car_width) // 2
            fire_y = car_rect.y - (fire_img.get_height() - car_height) // 2
            screen.blit(fire_img, (fire_x, fire_y))
            pygame.display.flip()
            pygame.time.delay(500)
            return True
    return False

def move_background(road_y1, road_y2):
    road_y1 += background_speed
    road_y2 += background_speed
    if road_y1 >= SCREEN_HEIGHT:
        road_y1 = -SCREEN_HEIGHT
    if road_y2 >= SCREEN_HEIGHT:
        road_y2 = -SCREEN_HEIGHT
    return road_y1, road_y2

def menu():
    menu_running = True
    while menu_running:
        screen.blit(start_bg_img, (0, 0))
        display_text("Street Dodge", menu_font, MENU_TEXT_COLOR, SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 4)
        
        # Draw buttons
        display_button("Start Game", SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2, BUTTON_START_Y, BUTTON_WIDTH, BUTTON_HEIGHT, GREEN)
        display_button("Exit Game", SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2, BUTTON_EXIT_Y, BUTTON_WIDTH, BUTTON_HEIGHT, RED)

        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                if (SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2 <= mouse_x <= SCREEN_WIDTH // 2 + BUTTON_WIDTH // 2 
                        and BUTTON_START_Y <= mouse_y <= BUTTON_START_Y + BUTTON_HEIGHT):
                    return "start"
                elif (SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2 <= mouse_x <= SCREEN_WIDTH // 2 + BUTTON_WIDTH // 2 
                        and BUTTON_EXIT_Y <= mouse_y <= BUTTON_EXIT_Y + BUTTON_HEIGHT):
                    pygame.quit()
                    sys.exit()

def game_over_screen(final_score):
    while True:
        screen.blit(game_over_bg_img, (0, 0))
        display_text("Game Over", game_over_font, GAME_OVER_TEXT_COLOR, SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 4)

        display_text(f"Final Score: {final_score}", small_font, BLACK, SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 5)
        
        display_button("Restart Game", SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2, BUTTON_START_Y, BUTTON_WIDTH, BUTTON_HEIGHT, BLUE)
        display_button("Exit Game", SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2, BUTTON_EXIT_Y, BUTTON_WIDTH, BUTTON_HEIGHT, RED)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                if (SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2 <= mouse_x <= SCREEN_WIDTH // 2 + BUTTON_WIDTH // 2 
                        and BUTTON_START_Y <= mouse_y <= BUTTON_START_Y + BUTTON_HEIGHT):
                    return "restart"
                elif (SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2 <= mouse_x <= SCREEN_WIDTH // 2 + BUTTON_WIDTH // 2 
                        and BUTTON_EXIT_Y <= mouse_y <= BUTTON_EXIT_Y + BUTTON_HEIGHT):
                    pygame.quit()
                    sys.exit()

while True:
    action = menu()
    if action == "start":
        car_x = SCREEN_WIDTH // 2 - car_width // 2
        car_y = SCREEN_HEIGHT - car_height - 10
        obstacles = []
        score = 0
        last_obstacle_time = pygame.time.get_ticks()
        last_speed_increase_time = pygame.time.get_ticks()
        road_y1 = 0
        road_y2 = -SCREEN_HEIGHT
        running = True

        while running:
            road_y1, road_y2 = move_background(road_y1, road_y2)
            screen.blit(road_img, (0, road_y1))
            screen.blit(road_img, (0, road_y2))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and car_x > 0:
                car_x -= car_speed
            if keys[pygame.K_RIGHT] and car_x < SCREEN_WIDTH - car_width:
                car_x += car_speed
            if keys[pygame.K_UP] and car_y > 0:
                car_y -= car_speed
            if keys[pygame.K_DOWN] and car_y < SCREEN_HEIGHT - car_height:

                car_y += car_speed

            current_time = pygame.time.get_ticks()
            if current_time - last_speed_increase_time > speed_increase_interval:
                car_speed += 2
                last_speed_increase_time = current_time

            if current_time - last_obstacle_time > obstacle_frequency:
                obstacles.append(create_obstacle())
                last_obstacle_time = current_time

            move_obstacles(obstacles)

            car_rect = pygame.Rect(car_x, car_y, car_width, car_height)
            if check_collision(car_rect, obstacles):
                running = False
                action = game_over_screen(score)
                if action == "restart":
                    break

            screen.blit(car_img, (car_x, car_y))
            for obstacle in obstacles:
                screen.blit(obstacle_img, (obstacle.x, obstacle.y))

            display_score()
            pygame.display.flip()
            pygame.time.Clock().tick(30)

pygame.quit()
sys.exit()
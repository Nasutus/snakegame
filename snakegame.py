import pygame
import random
import sys

# ====================== CONFIGURATION ======================
WIDTH, HEIGHT = 600, 600
GRID_SIZE = 20
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = HEIGHT // GRID_SIZE

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# ====================== INITIALIZATION ======================
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# ====================== GAME VARIABLES ======================
snake = [(10, 10), (9, 10), (8, 10)]          # list of (x, y) tuples
direction = (1, 0)  # (dx, dy)
food = (15, 15)
score = 0
game_over = False
running = True

# ====================== HELPER FUNCTIONS ======================

def init_game():
    """Reset all game variables to start a new game"""
    
    global snake, direction, food, score, game_over
    snake = [(10, 10), (9, 10), (8, 10)]          # list of (x, y) tuples
    direction = (1, 0)  # (dx, dy)
    food = (15, 15)
    score = 0
    game_over = False



def generate_food():
    """Generate food at a random position not on the snake"""
    
    global food
    new_x = random.randint(1, 29)
    new_y = random.randint(1, 29)
    new_xy = (new_x, new_y)
    if new_xy in snake:
        generate_food()
    else: 
        food = (new_xy)
        pass




def check_collision():
    """Check if snake hit wall or itself"""
    
    snakehead = list(snake[0])
    if snakehead[1] > GRID_HEIGHT-1 or snakehead[0] > GRID_WIDTH-1 or snakehead[0] < 0 or snakehead[1] < 0:
        return True
    elif snake[0] in snake[1:]:
        return True
    pass


def move_snake():
    """Move the snake in the current direction"""
    
    newhead = list(snake[0])
    newhead[0] += direction[0]
    newhead[1] += direction[1]
    
    snake.insert(0, tuple(newhead))
    if check_eat_food()== False:
        snake.pop(-1)
        
    pass


def check_eat_food():
    """Check if snake ate food, grow if yes"""
    global score
    if snake[0] == food:
        score += 1
        generate_food()
        return True
    return False


def handle_input(key):
    """Handle keyboard input for direction"""
    
    global direction
    if key == pygame.K_UP:
        if direction != (0, 1):
            direction = (0, -1)
    elif key == pygame.K_DOWN:
        if direction != (0, -1):
            direction = (0, 1)
    elif key == pygame.K_LEFT:
        if direction != (1, 0):
            direction = (-1, 0)
    elif key == pygame.K_RIGHT:
        if direction != (-1, 0):
            direction = (1, 0)
    pass


def draw():
    """Draw everything on screen"""
    
    #background
    screen.fill(BLACK)
    
    #snake
    for snakesection in snake:
        pygame.draw.rect(screen, GREEN, pygame.Rect((snakesection[0]*GRID_SIZE), (snakesection[1]*GRID_SIZE), GRID_SIZE, GRID_SIZE))
    
    #food
    pygame.draw.rect(screen, RED, pygame.Rect((food[0]*GRID_SIZE), (food[1]*GRID_SIZE), GRID_SIZE, GRID_SIZE))
    
    #score
    scoretext = font.render(str(score), True, WHITE)
    screen.blit(scoretext, (10, 10))

    #game over and restart text
    if game_over:
        gameovertext = font.render("game over", True, WHITE)
        screen.blit(gameovertext, (240, 240))
        restarttext = font.render("press SPACE to restart", True, WHITE)
        screen.blit(restarttext, (170, 270))
        
        pass
    
    pygame.display.flip()


# ====================== MAIN GAME LOOP ======================
def main():
    global running, game_over
    
    init_game()
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN and not game_over:
                handle_input(event.key)
                pass
            
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    main()
                    
        if not game_over:
            move_snake()
            check_eat_food()
            
            if check_collision():
                game_over = True
        
        draw()
        clock.tick(10)  # Game speed (higher = faster)
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
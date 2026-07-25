import pygame
import random
import sys

# --- Initialization ---
pygame.init()
pygame.mixer.init()

# --- Game Settings ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
GREEN = (0, 155, 0)

# --- Asset Loading ---
try:
    # Graphics
    background_img = pygame.image.load('assets/background.png')
    background_img = pygame.transform.scale(background_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
    head_img = pygame.transform.scale(pygame.image.load('assets/snake_head.png'), (GRID_SIZE, GRID_SIZE))
    body_img = pygame.transform.scale(pygame.image.load('assets/snake_body.png'), (GRID_SIZE, GRID_SIZE))
    apple_img = pygame.transform.scale(pygame.image.load('assets/apple.png'), (GRID_SIZE, GRID_SIZE))

    # Audio
    eat_sound = pygame.mixer.Sound('assets/eat_sound.wav')
    game_over_sound = pygame.mixer.Sound('assets/game_over_sound.wav')
    pygame.mixer.music.load('assets/background_music.mp3')
    pygame.mixer.music.set_volume(0.3)  # Set background music volume
    eat_sound.set_volume(0.5)

except FileNotFoundError as e:
    print(f"Error: Asset file not found. Make sure you have the 'assets' folder with all required files.")
    print(e)
    sys.exit()


# --- Game Window ---
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Modern Snake")

clock = pygame.time.Clock()

# --- Helper Functions ---

def spawn_food():
    """Spawns food at a random position, not adjacent to borders."""
    while True:
        # Position is at least 1 grid unit away from each border
        x = random.randint(1, GRID_WIDTH - 2)
        y = random.randint(1, GRID_HEIGHT - 2)
        pos = (x, y)
        # Ensure food doesn't spawn on the snake
        if pos not in snake_segments:
            return pos

def draw_grid():
    """Draws a subtle grid on the background for better orientation."""
    for x in range(0, SCREEN_WIDTH, GRID_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (0, y), (SCREEN_WIDTH, y))

def draw_text(text, font, color, surface, x, y, is_center=True):
    """Utility function to draw text on the screen."""
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect()
    if is_center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    surface.blit(text_obj, text_rect)


# --- Game State Variables ---
def reset_game():
    """Resets the game to its initial state."""
    global snake_segments, direction, score, food_pos, game_over
    
    # Initial snake position and direction
    start_x = GRID_WIDTH // 2
    start_y = GRID_HEIGHT // 2
    snake_segments = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
    direction = 'RIGHT'
    
    # Initial score and food
    score = 0
    food_pos = spawn_food()
    game_over = False
    
    # Start background music
    pygame.mixer.music.play(-1) # -1 loops the music


# --- Game Loop ---
def game_loop():
    """The main loop of the game."""
    global direction, game_over, food_pos, score, snake_segments
    
    running = True
    reset_game()

    while running:
        if game_over:
            # Game Over Screen
            pygame.mixer.music.stop()
            screen.blit(background_img, (0, 0))
            draw_text("Game Over", pygame.font.Font(None, 100), RED, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 3)
            draw_text(f"Final Score: {score}", pygame.font.Font(None, 50), WHITE, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
            draw_text("Press 'R' to Restart or 'Q' to Quit", pygame.font.Font(None, 40), WHITE, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 60)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        running = False
                    if event.key == pygame.K_r:
                        reset_game()
            continue

        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != 'DOWN':
                    direction = 'UP'
                elif event.key == pygame.K_DOWN and direction != 'UP':
                    direction = 'DOWN'
                elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                    direction = 'LEFT'
                elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                    direction = 'RIGHT'

        # --- Snake Movement ---
        head_x, head_y = snake_segments[0]
        if direction == 'UP':
            new_head = (head_x, head_y - 1)
        elif direction == 'DOWN':
            new_head = (head_x, head_y + 1)
        elif direction == 'LEFT':
            new_head = (head_x - 1, head_y)
        else: # RIGHT
            new_head = (head_x + 1, head_y)
        
        snake_segments.insert(0, new_head)

        # --- Collision Detection ---
        # Wall collision
        if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
            game_over_sound.play()
            game_over = True
        
        # Self collision
        if new_head in snake_segments[1:]:
            game_over_sound.play()
            game_over = True

        # Food collision
        if new_head == food_pos:
            score += 10
            eat_sound.play()
            food_pos = spawn_food()
        else:
            snake_segments.pop()

        # --- Drawing ---
        screen.blit(background_img, (0, 0))
        draw_grid()

        # Draw food
        screen.blit(apple_img, (food_pos[0] * GRID_SIZE, food_pos[1] * GRID_SIZE))

        # Draw snake
        head = snake_segments[0]
        screen.blit(head_img, (head[0] * GRID_SIZE, head[1] * GRID_SIZE))
        for segment in snake_segments[1:]:
            screen.blit(body_img, (segment[0] * GRID_SIZE, segment[1] * GRID_SIZE))

        # Draw score
        draw_text(f"Score: {score}", pygame.font.Font(None, 40), WHITE, screen, 10, 10, is_center=False)
        
        pygame.display.flip()
        clock.tick(10) # Snake speed

    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    game_loop()
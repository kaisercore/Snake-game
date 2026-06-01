from pygame import*
from random import*
import json

init()

file_name = 'records.json'
file_name_diff = 'diff.json'
WIDTH = 600
HEIGHT = 600

def save_diff(difficulaty):
    with open(file_name_diff, 'w')as f:
        json.dump(difficulaty, f,ensure_ascii=False,indent=4)
        
def load_diff():
    try:
        with open(file_name_diff, 'r')as f:
            return json.load(f)
    except FileNotFoundError:
        return {
                'cell_size': 30,
                'speed': 5,
                'difficulaty':"easy"
                    }
diffucality = load_diff()
cell_size = diffucality["cell_size"]
game_diff = diffucality["difficulaty"]

BLACK=(0,0,0)
GREEN=(0,255,0)
RED=(255,0,0)
WHITE=(255,255,255)
YELLOW=(255,255,0)
BLUE=(0,0,255)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)

screen = display.set_mode((WIDTH, HEIGHT + 75))
display.set_caption("Snake")
clock = time.Clock()

small_font = font.SysFont(None, 18)
game_font = font.SysFont(None, 36) 
avarage_big_font = font.SysFont(None,48)
big_font = font.SysFont(None, 72)       

snake = [
    [5 * cell_size, 5 * cell_size],
    [4 * cell_size, 5 * cell_size],
    [3 * cell_size, 5 * cell_size]
]

score = 0
dx = cell_size
dy = 0

# Флаг для отслеживания нового рекорда
is_new_record = False

def load_record_stats():
    try:
        with open(file_name,'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {
            "Лёгкая сложность":0,
            "Средняя сложность":0,
            "Сложная сложность":0
        }
records = load_record_stats()

def save_record_stats(score_diff):
    global records
    
    if game_diff == "easy":
        if records["Лёгкая сложность"] < score_diff:
            records["Лёгкая сложность"] = score_diff
            
    elif game_diff == "mid":
        if records["Средняя сложность"] < score_diff:
            records["Средняя сложность"] = score_diff
            
    elif game_diff == "hard":
        if records["Сложная сложность"] < score_diff:
            records["Сложная сложность"] = score_diff

    with open(file_name,'w')as file:
        json.dump(records, file , ensure_ascii=False, indent=4)

def generate_apple():
    while True:
        x = randint(1, (WIDTH // cell_size) - 1) * cell_size
        y = randint(1, (HEIGHT // cell_size) - 1) * cell_size
        if [x, y] not in snake:
            return [x, y]

apple = generate_apple()

def draw_grid():
    for x in range(0, WIDTH, cell_size):
        draw.line(screen, BLACK, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, cell_size):
        draw.line(screen, BLACK, (0, y), (WIDTH, y))

def draw_score():
    draw.rect(screen, BLACK, (0, HEIGHT, WIDTH, 75))
    score_text = game_font.render(f"Счёт: {score}", True, YELLOW)
    score_text_rect = score_text.get_rect(center=(WIDTH // 2, HEIGHT + 37))
    screen.blit(score_text, score_text_rect)

def draw_game():
    for segment in snake:
        draw.rect(screen, GREEN, (segment[0], segment[1], cell_size, cell_size))
    draw.rect(screen, RED, (apple[0], apple[1], cell_size, cell_size))

def menu():
    screen.fill(BLUE)
    menu_text = big_font.render("Меню", True, WHITE)
    menu_text_rect = menu_text.get_rect(center=(WIDTH // 2, 80))
    screen.blit(menu_text, menu_text_rect)

    y_offset = 140
    title_text = game_font.render("Рекорды:", True, YELLOW)
    title_rect = title_text.get_rect(center=(WIDTH // 2, y_offset))
    screen.blit(title_text, title_rect)
    y_offset += 40
    for difficulty, record in records.items():
        record_text = game_font.render(f"{difficulty}: {record}", True, WHITE)
        record_rect = record_text.get_rect(center=(WIDTH // 2, y_offset))
        screen.blit(record_text, record_rect)
        y_offset += 40

    play_button = Rect(WIDTH//2 - 100, 325, 200, 50)
    draw.rect(screen, GREEN, play_button)
    play_text = game_font.render("Играть", True, BLACK)
    play_text_rect = play_text.get_rect(center=play_button.center)
    screen.blit(play_text, play_text_rect)

    change_button = Rect(WIDTH//2 - 175, 400, 350, 50)
    draw.rect(screen, GREEN, change_button)
    change_text = game_font.render("Поменять режим сложности", True, BLACK)
    change_text_rect = change_text.get_rect(center=change_button.center)
    screen.blit(change_text, change_text_rect)

    exit_button = Rect(WIDTH // 2 - 100, 475, 200, 50)
    draw.rect(screen, RED, exit_button)
    exit_text = game_font.render("Выход", True, WHITE)
    exit_text_rect = exit_text.get_rect(center=exit_button.center)
    screen.blit(exit_text, exit_text_rect)
    
    return play_button, exit_button, change_button

def reset_game():
    global snake, score, dx, dy, apple, is_new_record
    snake = [
        [5 * cell_size, 5 * cell_size],
        [4 * cell_size, 5 * cell_size],
        [3 * cell_size, 5 * cell_size]
    ]
    score = 0
    dx = cell_size
    dy = 0
    apple = generate_apple()
    is_new_record = False 

def change():
    screen.fill(BLACK)
    
    if game_diff == 'easy':
        draw.rect(screen, WHITE, (WIDTH // 2 - 105, HEIGHT - 435, 210, 80))
    elif game_diff == 'mid':
        draw.rect(screen, WHITE, (WIDTH // 2 - 105, HEIGHT - 325, 210, 80))
    elif game_diff == 'hard':
        draw.rect(screen, WHITE, (WIDTH // 2 - 105, HEIGHT - 215, 210, 80))

    easy_button = Rect(WIDTH // 2 - 100, HEIGHT -430 , 200, 70)
    mid_button = Rect(WIDTH // 2 -100, HEIGHT - 320, 200, 70 )
    hard_button = Rect(WIDTH // 2 -100, HEIGHT - 210, 200, 70)
    exit_to_menu = Rect(WIDTH // 2 -100, HEIGHT - 100 , 200, 70 )
    
    draw.rect(screen, GREEN, easy_button)
    easy_text = game_font.render("Лёгкая", True, WHITE)
    easy_text_rect = easy_text.get_rect(center=easy_button.center)
    screen.blit(easy_text, easy_text_rect)
    
    draw.rect(screen, ORANGE, mid_button)
    mid_text = game_font.render("Средняя", True, WHITE)
    mid_text_rect = mid_text.get_rect(center=mid_button.center)
    screen.blit(mid_text, mid_text_rect)
    
    draw.rect(screen, RED, hard_button)
    hard_text = game_font.render("Сложная", True, WHITE)
    hard_text_rect = hard_text.get_rect(center=hard_button.center)
    screen.blit(hard_text, hard_text_rect)

    draw.rect(screen, PURPLE, exit_to_menu)
    exit_to_menu_text = game_font.render("Выход", True, WHITE)
    exit_to_menu_text_rect = exit_to_menu_text.get_rect(center=exit_to_menu.center)
    screen.blit(exit_to_menu_text, exit_to_menu_text_rect)
    
    return easy_button, mid_button, hard_button, exit_to_menu
            
def lose():
    global score, records, is_new_record
    
    screen.fill(RED)
    width_lose = 300
    height_lose = 300
    lose_x = (WIDTH - width_lose) // 2
    lose_y = (HEIGHT - height_lose) // 2
    
    draw.rect(screen,BLACK, (lose_x,lose_y, 300, 375))
    
    restart_button = Rect(lose_x + 50, lose_y + 100 , 200 , 50)
    draw.rect(screen, GREEN, restart_button)
    restart_text = game_font.render("Начать заново", True, WHITE)
    restart_text_rect = restart_text.get_rect(center=restart_button.center)
    screen.blit(restart_text, restart_text_rect)
    
    exit_menu_button = Rect(lose_x + 75, lose_y + 200 , 150 , 50)
    draw.rect(screen, GREEN, exit_menu_button)
    exit_menu_text = game_font.render("Меню", True, WHITE)
    exit_menu_text_rect = exit_menu_text.get_rect(center=exit_menu_button.center)
    screen.blit(exit_menu_text, exit_menu_text_rect)
    
    game_over_text = avarage_big_font.render("Игра Окончена", True, RED)
    game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, lose_y + 50))
    screen.blit(game_over_text, game_over_rect)
    
    if is_new_record:
        text_new_record = f"Новый рекорд: {score}"
    else:
        text_new_record = f"Счёт: {score}"
            
    record_text = avarage_big_font.render(text_new_record, True, YELLOW)
    record_rect = record_text.get_rect(center=(WIDTH // 2, lose_y + 300))
    screen.blit(record_text, record_rect)
            
    return restart_button , exit_menu_button

def pause_func():
    pause_surface = Surface((WIDTH, HEIGHT + 75))
    pause_surface.set_alpha(128)  
    pause_surface.fill(BLACK)
    screen.blit(pause_surface, (0, 0))
    
    width_pause = 300
    height_pause = 300
    pause_x = (WIDTH - width_pause) // 2
    pause_y = (HEIGHT - height_pause) // 2
    
    draw.rect(screen, BLACK,(pause_x, pause_y, width_pause, height_pause))
    draw.rect(screen, WHITE,(pause_x, pause_y, width_pause, height_pause), 3)  # Рамка
    
    resume_button = Rect(pause_x + 50, pause_y + 100 , 200 , 50)
    draw.rect(screen, GREEN, resume_button)
    resume_text = game_font.render("Продолжить", True, BLACK)
    resume_text_rect = resume_text.get_rect(center=resume_button.center)
    screen.blit(resume_text, resume_text_rect)
    
    exit_to_menu_button = Rect(pause_x + 50, pause_y + 200 , 200 , 50)
    draw.rect(screen, RED, exit_to_menu_button)
    exit_to_menu_text = game_font.render("Выйти в меню", True, WHITE)
    exit_to_menu_text_rect = exit_to_menu_text.get_rect(center=exit_to_menu_button.center)
    screen.blit(exit_to_menu_text, exit_to_menu_text_rect)
    
    pause_text = avarage_big_font.render("ПАУЗА", True, YELLOW)
    pause_rect = pause_text.get_rect(center=(WIDTH // 2, pause_y + 50))
    screen.blit(pause_text, pause_rect)
    
    return resume_button, exit_to_menu_button

game_status = "menu"
running = True

while running:
    
    for Event in event.get():
        if Event.type == QUIT:
            running = False
        
        if Event.type == MOUSEBUTTONDOWN:
            mouse_pos = mouse.get_pos()
            if game_status == "menu":
                if play_button.collidepoint(mouse_pos):
                    game_status = "game"
                    reset_game()
                if change_button.collidepoint(mouse_pos):
                    game_status = "change"
                if exit_button.collidepoint(mouse_pos):
                    running = False
                    
            elif game_status == "change":
                if easy_butt.collidepoint(mouse_pos):
                    diff = {
                        'cell_size': 30,
                        'speed': 5,
                        'difficulaty': 'easy'
                    }
                    save_diff(diff)
                    diffucality = diff
                    cell_size = diffucality["cell_size"]
                    game_diff = diffucality["difficulaty"]
                    
                if mid_butt.collidepoint(mouse_pos):
                    diff = {
                        'cell_size': 20,
                        'speed': 10,
                        'difficulaty': 'mid'
                    }
                    save_diff(diff)
                    diffucality = diff
                    cell_size = diffucality["cell_size"]
                    game_diff = diffucality["difficulaty"]
                    
                if hard_butt.collidepoint(mouse_pos):
                    diff = {
                        'cell_size': 10,
                        'speed': 20,
                        'difficulaty': 'hard'
                    }
                    save_diff(diff)
                    diffucality = diff
                    cell_size = diffucality["cell_size"]
                    game_diff = diffucality["difficulaty"]
                    
                if exit_butt.collidepoint(mouse_pos):
                    diffucality = load_diff()
                    cell_size = diffucality["cell_size"]
                    game_diff = diffucality["difficulaty"]
                    game_status = "menu"
                    
            elif game_status == "lose":
                if restart_butt.collidepoint(mouse_pos):
                    game_status = "game"
                    reset_game()
                if exit_menu_butt.collidepoint(mouse_pos):
                    game_status = "menu"
                    reset_game()
                    
            elif game_status == "pause": 
                if resume_butt.collidepoint(mouse_pos):
                    game_status = "game" 
                if exit_to_menu_pause_butt.collidepoint(mouse_pos):
                    save_record_stats(score)  
                    game_status = "menu"
                    reset_game()
        
        if Event.type == KEYDOWN:
            if Event.key == K_q and game_status == "game":
                game_status = "pause"  
            elif Event.key == K_q and game_status == "pause":
                game_status = "game"  
                
            if game_status == "game":
                if Event.key == K_w and dy == 0:
                    dx = 0
                    dy = -cell_size
                if Event.key == K_a and dx == 0:
                    dx = -cell_size
                    dy = 0
                if Event.key == K_d and dx == 0:
                    dx = cell_size
                    dy = 0
                if Event.key == K_s and dy == 0:
                    dx = 0
                    dy = cell_size
    
    screen.fill(WHITE)
    
    if game_status == "menu":
        play_button, exit_button, change_button = menu()
    
    elif game_status == "game":
        head = [snake[0][0] + dx, snake[0][1] + dy]
        
        if (head[0] < 0 or head[0] >= WIDTH or
            head[1] < 0 or head[1] >= HEIGHT or
            head in snake):
        
            old_easy = records["Лёгкая сложность"]
            old_mid = records["Средняя сложность"]
            old_hard = records["Сложная сложность"]
        
            is_new_record = False
            
            if game_diff == "easy":
                if score > old_easy:
                    is_new_record = True
            elif game_diff == "mid":
                if score > old_mid:
                    is_new_record = True
            elif game_diff == "hard":
                if score > old_hard:
                    is_new_record = True
            
            save_record_stats(score)
            game_status = "lose"
        else:
            snake.insert(0, head)
            if head == apple:
                apple = generate_apple()
                score += 1
            else:
                snake.pop()
        draw_game()
        draw_grid()
        draw_score()
        
    elif game_status == "pause":  
        draw_game()
        draw_grid()
        draw_score()
        resume_butt, exit_to_menu_pause_butt = pause_func()
        
    elif game_status == "lose":
        restart_butt, exit_menu_butt = lose()
        
    elif game_status == "change":
        easy_butt, mid_butt, hard_butt, exit_butt = change()
        
    display.update()
    clock.tick(diffucality['speed'])

quit()
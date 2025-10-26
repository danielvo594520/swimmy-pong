import pygame
import sys

# Pygameの初期化
pygame.init()

# 画面の設定
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Step 9: パドルでボールを跳ね返す")

# 色の定義
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# パドルの設定
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
PADDLE_SPEED = 7
player_x = 50
player_y = 250

# 相手のパドル
computer_x = SCREEN_WIDTH - 50 - PADDLE_WIDTH
computer_y = 250

# ボールの設定
BALL_SIZE = 15
ball_x = SCREEN_WIDTH // 2 - BALL_SIZE // 2
ball_y = SCREEN_HEIGHT // 2 - BALL_SIZE // 2
ball_dx = 5
ball_dy = 3

# FPS設定
clock = pygame.time.Clock()
FPS = 60

# メインループ
running = True
while running:
    # イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # キー入力
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player_y > 0:
        player_y -= PADDLE_SPEED
    if keys[pygame.K_DOWN] and player_y < SCREEN_HEIGHT - PADDLE_HEIGHT:
        player_y += PADDLE_SPEED
    
    # ボールを動かす
    ball_x += ball_dx
    ball_y += ball_dy
    
    # ボールが上下の壁に当たったら跳ね返る
    if ball_y <= 0 or ball_y >= SCREEN_HEIGHT - BALL_SIZE:
        ball_dy = -ball_dy
    
    # プレイヤーのパドルとの衝突判定
    if (ball_x <= player_x + PADDLE_WIDTH and
        ball_y + BALL_SIZE >= player_y and
        ball_y <= player_y + PADDLE_HEIGHT):
        ball_dx = abs(ball_dx)  # 必ず右向きに
    
    # コンピューターのパドルとの衝突判定
    if (ball_x + BALL_SIZE >= computer_x and
        ball_y + BALL_SIZE >= computer_y and
        ball_y <= computer_y + PADDLE_HEIGHT):
        ball_dx = -abs(ball_dx)  # 必ず左向きに
    
    # コンピューターのパドルがボールを追いかける
    if computer_y + PADDLE_HEIGHT // 2 < ball_y + BALL_SIZE // 2:
        if computer_y < SCREEN_HEIGHT - PADDLE_HEIGHT:
            computer_y += 5
    elif computer_y + PADDLE_HEIGHT // 2 > ball_y + BALL_SIZE // 2:
        if computer_y > 0:
            computer_y -= 5
    
    # 画面を黒で塗りつぶす
    screen.fill(BLACK)
    
    # パドルを描く
    pygame.draw.rect(screen, WHITE, (player_x, player_y, PADDLE_WIDTH, PADDLE_HEIGHT))
    pygame.draw.rect(screen, WHITE, (computer_x, computer_y, PADDLE_WIDTH, PADDLE_HEIGHT))
    
    # ボールを描く
    pygame.draw.rect(screen, WHITE, (ball_x, ball_y, BALL_SIZE, BALL_SIZE))
    
    # 画面を更新
    pygame.display.flip()
    
    # FPSを60に制限
    clock.tick(FPS)

# 終了処理
pygame.quit()
sys.exit()


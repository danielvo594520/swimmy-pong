import pygame
import sys

# Pygameの初期化
pygame.init()

# 画面の設定
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Step 10: スコアを追加（完成版）")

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

# スコア
player_score = 0
computer_score = 0

# フォント
font = pygame.font.Font(None, 74)
small_font = pygame.font.Font(None, 36)

# ゲームオーバーフラグ
game_over = False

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
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_over:
                # ゲームリセット
                player_score = 0
                computer_score = 0
                ball_x = SCREEN_WIDTH // 2 - BALL_SIZE // 2
                ball_y = SCREEN_HEIGHT // 2 - BALL_SIZE // 2
                ball_dx = 5
                ball_dy = 3
                game_over = False
    
    if not game_over:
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
            ball_dx = abs(ball_dx)
        
        # コンピューターのパドルとの衝突判定
        if (ball_x + BALL_SIZE >= computer_x and
            ball_y + BALL_SIZE >= computer_y and
            ball_y <= computer_y + PADDLE_HEIGHT):
            ball_dx = -abs(ball_dx)
        
        # コンピューターのパドルがボールを追いかける
        if computer_y + PADDLE_HEIGHT // 2 < ball_y + BALL_SIZE // 2:
            if computer_y < SCREEN_HEIGHT - PADDLE_HEIGHT:
                computer_y += 5
        elif computer_y + PADDLE_HEIGHT // 2 > ball_y + BALL_SIZE // 2:
            if computer_y > 0:
                computer_y -= 5
        
        # ボールが左端を超えたらコンピューターの得点
        if ball_x < 0:
            computer_score += 1
            ball_x = SCREEN_WIDTH // 2 - BALL_SIZE // 2
            ball_y = SCREEN_HEIGHT // 2 - BALL_SIZE // 2
            ball_dx = 5
            ball_dy = 3
        
        # ボールが右端を超えたらプレイヤーの得点
        if ball_x > SCREEN_WIDTH:
            player_score += 1
            ball_x = SCREEN_WIDTH // 2 - BALL_SIZE // 2
            ball_y = SCREEN_HEIGHT // 2 - BALL_SIZE // 2
            ball_dx = -5
            ball_dy = 3
        
        # ゲームオーバー判定（5点先取）
        if player_score >= 5 or computer_score >= 5:
            game_over = True
    
    # 画面を黒で塗りつぶす
    screen.fill(BLACK)
    
    # パドルを描く
    pygame.draw.rect(screen, WHITE, (player_x, player_y, PADDLE_WIDTH, PADDLE_HEIGHT))
    pygame.draw.rect(screen, WHITE, (computer_x, computer_y, PADDLE_WIDTH, PADDLE_HEIGHT))
    
    # ボールを描く
    pygame.draw.rect(screen, WHITE, (ball_x, ball_y, BALL_SIZE, BALL_SIZE))
    
    # 中央線を描く
    for i in range(0, SCREEN_HEIGHT, 20):
        pygame.draw.rect(screen, WHITE, (SCREEN_WIDTH // 2 - 2, i, 4, 10))
    
    # スコアを表示
    player_text = font.render(str(player_score), True, WHITE)
    computer_text = font.render(str(computer_score), True, WHITE)
    screen.blit(player_text, (SCREEN_WIDTH // 4, 50))
    screen.blit(computer_text, (SCREEN_WIDTH * 3 // 4, 50))
    
    # ゲームオーバー表示
    if game_over:
        if player_score > computer_score:
            result_text = font.render("YOU WIN!", True, WHITE)
        else:
            result_text = font.render("YOU LOSE!", True, WHITE)
        restart_text = small_font.render("Press SPACE to restart", True, WHITE)
        screen.blit(result_text, (SCREEN_WIDTH // 2 - result_text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2 + 30))
    
    # 画面を更新
    pygame.display.flip()
    
    # FPSを60に制限
    clock.tick(FPS)

# 終了処理
pygame.quit()
sys.exit()


# Pongゲーム作成ガイド - ステップバイステップ

このガイドでは、Pongゲームを10のステップで少しずつ作っていきます。

各ステップで1つの機能を追加していくので、焦らず1つずつ進めましょう！

## 学習の進め方

1. 各ステップの説明を読む
2. コードを書く（または提供されたファイルを実行）
3. 動作確認する
4. 理解できたら次のステップへ

わからない関数があったら、[Pygame関数ガイド](pygame_functions_guide.md)を見てください。

---

## ステップ一覧

- **ステップ1**: [黒い画面を表示](#ステップ1-黒い画面を表示)
- **ステップ2**: [白い四角を表示](#ステップ2-白い四角を表示)
- **ステップ3**: [四角を動かす](#ステップ3-四角を動かすキー操作)
- **ステップ4**: [画面外に出ないようにする](#ステップ4-画面外に出ないようにする)
- **ステップ5**: [ボールを追加](#ステップ5-ボールを追加)
- **ステップ6**: [ボールを動かす](#ステップ6-ボールを動かす)
- **ステップ7**: [ボールを壁で跳ね返す](#ステップ7-ボールを壁で跳ね返す)
- **ステップ8**: [相手のパドルを追加](#ステップ8-相手のパドルを追加)
- **ステップ9**: [パドルでボールを跳ね返す](#ステップ9-パドルでボールを跳ね返す)
- **ステップ10**: [スコアを追加](#ステップ10-スコアを追加)

---

## ステップ1: 黒い画面を表示

### 目標
Pygameで黒い画面を表示して、×ボタンで閉じられるようにします。

### 学ぶこと
- Pygameの基本的な使い方
- ゲームループの仕組み
- イベント処理

### コード

```python
import pygame
import sys

# Pygameの初期化
pygame.init()

# 画面の設定
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Step 1: 黒い画面")

# 色の定義
BLACK = (0, 0, 0)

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
    
    # 画面を黒で塗りつぶす
    screen.fill(BLACK)
    
    # 画面を更新
    pygame.display.flip()
    
    # FPSを60に制限
    clock.tick(FPS)

# 終了処理
pygame.quit()
sys.exit()
```

### 実行方法

```bash
python step01_window.py
```

### 確認すること

✅ 黒い画面が表示される  
✅ ×ボタンで画面が閉じる  
✅ エラーが出ない

### 解説

**ゲームループとは？**

```python
while running:  # runningがTrueの間、ずっと繰り返す
    # 1. イベント処理（キー入力など）
    # 2. ゲームの計算（位置の更新など）
    # 3. 描画（画面に絵を描く）
    # 4. 画面更新
    # 5. 速度制限
```

これを1秒間に60回繰り返すことで、ゲームが動きます。

---

## ステップ2: 白い四角を表示

### 目標
画面の左側に白い四角（パドル）を表示します。

### 学ぶこと
- 四角形の描画
- 座標の使い方

### 追加するコード

色の定義に追加：
```python
WHITE = (255, 255, 255)
```

変数を追加（メインループの前）：
```python
# パドルの設定
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
player_x = 50
player_y = 250  # 画面の中央あたり
```

描画処理に追加（`screen.fill(BLACK)` の後）：
```python
# パドルを描く
pygame.draw.rect(screen, WHITE, (player_x, player_y, PADDLE_WIDTH, PADDLE_HEIGHT))
```

### 確認すること

✅ 画面の左側に白い縦長の四角が表示される  
✅ 四角の位置は x=50, y=250  
✅ 四角のサイズは 幅15, 高さ100

### 解説

**`pygame.draw.rect(screen, WHITE, (x, y, 幅, 高さ))`**

- `x, y`: 四角の左上の座標
- `幅, 高さ`: 四角のサイズ

```
     x=50
      ↓
y=250 → ┌──┐ ← 幅=15
        │  │
        │  │ ← 高さ=100
        │  │
        └──┘
```

---

## ステップ3: 四角を動かす（キー操作）

### 目標
上下矢印キーでパドルを動かせるようにします。

### 学ぶこと
- キー入力の取得
- 変数の更新

### 追加するコード

速度の設定（変数のところに追加）：
```python
PADDLE_SPEED = 7
```

キー入力処理（メインループの中、イベント処理の後）：
```python
# キー入力
keys = pygame.key.get_pressed()
if keys[pygame.K_UP]:
    player_y -= PADDLE_SPEED  # 上に移動
if keys[pygame.K_DOWN]:
    player_y += PADDLE_SPEED  # 下に移動
```

### 確認すること

✅ 上矢印キーを押すとパドルが上に動く  
✅ 下矢印キーを押すとパドルが下に動く  
✅ キーを離すとパドルが止まる  
✅ キーを押し続けるとパドルが移動し続ける

### 解説

**Y座標と移動の関係**

```
Y座標が小さい（上）
        ↑
    player_y -= 7  （上に移動）
        │
        □ パドル
        │
    player_y += 7  （下に移動）
        ↓
Y座標が大きい（下）
```

Pygameでは、Y座標が増えると**下に移動**します。

---

## ステップ4: 画面外に出ないようにする

### 目標
パドルが画面の外に出ないように制限します。

### 学ぶこと
- 条件分岐の応用
- 境界チェック

### 修正するコード

キー入力処理を以下のように変更：
```python
# キー入力
keys = pygame.key.get_pressed()
if keys[pygame.K_UP] and player_y > 0:  # 上端チェック
    player_y -= PADDLE_SPEED
if keys[pygame.K_DOWN] and player_y < SCREEN_HEIGHT - PADDLE_HEIGHT:  # 下端チェック
    player_y += PADDLE_SPEED
```

### 確認すること

✅ パドルが画面の上端で止まる  
✅ パドルが画面の下端で止まる  
✅ パドルが画面から消えない

### 解説

**境界チェックの仕組み**

**上端のチェック**: `player_y > 0`
```
Y=0（上端）──────
    │
    ↓ player_y が 0 より大きければ上に移動OK
    □ パドル
```

**下端のチェック**: `player_y < SCREEN_HEIGHT - PADDLE_HEIGHT`
```
    □ パドル
    ↓ player_y がこの値より小さければ下に移動OK
    │
Y=500（下端 - パドルの高さ）──────
Y=600（画面の下端）──────
```

`and` を使うことで、「キーが押されている」**かつ**「範囲内」のときだけ動きます。

---

## ステップ5: ボールを追加

### 目標
画面の中央にボール（白い四角）を表示します。

### 学ぶこと
- 複数のオブジェクトの管理

### 追加するコード

変数を追加：
```python
# ボールの設定
BALL_SIZE = 15
ball_x = SCREEN_WIDTH // 2 - BALL_SIZE // 2  # 画面の中央
ball_y = SCREEN_HEIGHT // 2 - BALL_SIZE // 2
```

描画処理に追加：
```python
# ボールを描く
pygame.draw.rect(screen, WHITE, (ball_x, ball_y, BALL_SIZE, BALL_SIZE))
```

### 確認すること

✅ 画面の中央に小さい白い四角（ボール）が表示される  
✅ パドルも表示されている  
✅ パドルは動かせる

### 解説

**画面の中央に配置する計算**

```python
SCREEN_WIDTH // 2  # 画面の幅の半分 = 400
- BALL_SIZE // 2   # ボールのサイズの半分を引く = 7.5（切り捨てて7）
# 結果: 393

# なぜ引くのか？
# 座標は左上の点なので、サイズの半分を引くことで
# ボールの中心が画面の中央に来る
```

```
        画面の中央
            │
            ↓
        ┌───┼───┐
        │ ■ │   │  ■ がボール
        └───┼───┘
            │
    この位置にボールの左上を配置すると
    ボールの中心が画面の中央に来る
```

---

## ステップ6: ボールを動かす

### 目標
ボールを自動的に動かします。

### 学ぶこと
- 速度の概念
- 自動的な移動

### 追加するコード

速度の変数を追加：
```python
# ボールの速度
ball_dx = 5   # X方向の速度（右に5ピクセル）
ball_dy = 3   # Y方向の速度（下に3ピクセル）
```

ボールの移動処理（キー入力の後）：
```python
# ボールを動かす
ball_x += ball_dx
ball_y += ball_dy
```

### 確認すること

✅ ボールが斜めに動く  
✅ ボールが画面の外に出ていく

### 解説

**速度（velocity）とは？**

```python
ball_dx = 5  # 1フレームあたり右に5ピクセル
ball_dy = 3  # 1フレームあたり下に3ピクセル
```

毎フレーム（1秒間に60回）この値が足されるので、ボールが動いて見えます。

```
     スタート
        ●
         ＼  dx=5, dy=3 なので
          ＼ 右下に斜めに動く
           ＼
            ●
```

---

## ステップ7: ボールを壁で跳ね返す

### 目標
ボールが画面の上下の壁に当たったら跳ね返るようにします。

### 学ぶこと
- 衝突判定
- 速度の反転

### 追加するコード

ボールの移動処理の後に追加：
```python
# ボールが上下の壁に当たったら跳ね返る
if ball_y <= 0 or ball_y >= SCREEN_HEIGHT - BALL_SIZE:
    ball_dy = -ball_dy  # Y方向の速度を反転
```

### 確認すること

✅ ボールが上の壁で跳ね返る  
✅ ボールが下の壁で跳ね返る  
✅ ボールが左右には跳ね返らず、画面外に出る

### 解説

**跳ね返りの仕組み**

```python
# 速度が 3 だったとき
ball_dy = 3   # 下に移動

# 壁に当たったら
ball_dy = -ball_dy  # → -3 に変わる

# 次のフレームから
ball_dy = -3  # 上に移動
```

```
    壁 ─────────
         ↓ dy = 3（下向き）
         ●
         ↑ dy = -3（上向き）
         │ 速度を反転！
```

**条件の意味**

```python
if ball_y <= 0:  # 上の壁
    # ボールのY座標が0以下

if ball_y >= SCREEN_HEIGHT - BALL_SIZE:  # 下の壁
    # ボールの下端が画面の下端に到達
```

---

## ステップ8: 相手のパドルを追加

### 目標
画面の右側にコンピューター用のパドルを追加し、簡単なAIで動かします。

### 学ぶこと
- AIの基礎
- 自動制御

### 追加するコード

変数を追加：
```python
# 相手のパドル
computer_x = SCREEN_WIDTH - 50 - PADDLE_WIDTH  # 画面の右側
computer_y = 250
```

コンピューターAIの処理（ボールの移動の後）：
```python
# コンピューターのパドルがボールを追いかける
if computer_y + PADDLE_HEIGHT // 2 < ball_y + BALL_SIZE // 2:
    # パドルの中心がボールの中心より上なら下に移動
    if computer_y < SCREEN_HEIGHT - PADDLE_HEIGHT:
        computer_y += 5
elif computer_y + PADDLE_HEIGHT // 2 > ball_y + BALL_SIZE // 2:
    # パドルの中心がボールの中心より下なら上に移動
    if computer_y > 0:
        computer_y -= 5
```

描画処理に追加：
```python
# 相手のパドルを描く
pygame.draw.rect(screen, WHITE, (computer_x, computer_y, PADDLE_WIDTH, PADDLE_HEIGHT))
```

### 確認すること

✅ 画面の右側にもう1つパドルが表示される  
✅ 右のパドルがボールを追いかけて動く  
✅ 右のパドルも画面外に出ない

### 解説

**簡単なAIの仕組み**

```
    パドルの中心
        │
    ┌───┼───┐
    │   │   │
    │   ●   │ ← パドル
    │   │   │
    └───┼───┘
        │
        ↓
    
    ボールの位置
        ●
        
ボールが下にある → パドルを下に動かす
ボールが上にある → パドルを上に動かす
```

パドルとボールの**中心**を比較することで、どちらに動けばいいか判断します。

---

## ステップ9: パドルでボールを跳ね返す

### 目標
ボールがパドルに当たったら跳ね返るようにします。

### 学ぶこと
- 矩形の衝突判定
- ゲームロジック

### 追加するコード

壁の跳ね返り処理の後に追加：
```python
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
```

### 確認すること

✅ ボールがプレイヤーのパドルで跳ね返る  
✅ ボールがコンピューターのパドルで跳ね返る  
✅ 跳ね返った後、反対方向に飛んでいく

### 解説

**衝突判定の仕組み**

プレイヤーのパドル（左側）の判定：

```python
if (ball_x <= player_x + PADDLE_WIDTH and  # ボールがパドルの範囲内（X）
    ball_y + BALL_SIZE >= player_y and      # ボールの下端がパドルの上端より下
    ball_y <= player_y + PADDLE_HEIGHT):    # ボールの上端がパドルの下端より上
```

図解：
```
        パドル
    ┌───────┐
    │       │
    │   ●   │ ← ボールがこの範囲にあれば当たり
    │       │
    └───────┘
    
X方向: ball_x <= player_x + PADDLE_WIDTH
Y方向: player_y <= ball_y <= player_y + PADDLE_HEIGHT
```

**速度の反転方法**

```python
ball_dx = abs(ball_dx)   # 必ず正の値（右向き）
ball_dx = -abs(ball_dx)  # 必ず負の値（左向き）
```

この方法を使うと、ボールがどの方向から来ても正しく跳ね返ります。

---

## ステップ10: スコアを追加

### 目標
得点機能を追加して、ゲームを完成させます。

### 学ぶこと
- スコアの管理
- 文字表示
- ゲームオーバー

### 追加するコード

変数を追加：
```python
# スコア
player_score = 0
computer_score = 0

# フォント
font = pygame.font.Font(None, 74)
small_font = pygame.font.Font(None, 36)

# ゲームオーバーフラグ
game_over = False
```

得点判定（パドルの衝突判定の後）：
```python
# ボールが左端を超えたらコンピューターの得点
if ball_x < 0:
    computer_score += 1
    # ボールをリセット
    ball_x = SCREEN_WIDTH // 2 - BALL_SIZE // 2
    ball_y = SCREEN_HEIGHT // 2 - BALL_SIZE // 2
    ball_dx = 5
    ball_dy = 3

# ボールが右端を超えたらプレイヤーの得点
if ball_x > SCREEN_WIDTH:
    player_score += 1
    # ボールをリセット
    ball_x = SCREEN_WIDTH // 2 - BALL_SIZE // 2
    ball_y = SCREEN_HEIGHT // 2 - BALL_SIZE // 2
    ball_dx = -5
    ball_dy = 3

# ゲームオーバー判定（5点先取）
if player_score >= 5 or computer_score >= 5:
    game_over = True
```

スコア表示（描画処理に追加）：
```python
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
```

ゲームオーバー時の処理（移動処理を条件分岐で囲む）：
```python
if not game_over:
    # キー入力
    # ボール移動
    # AI処理
    # などの処理
```

リスタート機能（イベント処理に追加）：
```python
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
```

### 確認すること

✅ 画面の上部にスコアが表示される  
✅ ボールがゴールに入るとスコアが増える  
✅ どちらかが5点取るとゲームオーバー  
✅ "YOU WIN!"または"YOU LOSE!"が表示される  
✅ スペースキーでゲームがリスタートできる

### 解説

**スコアの配置**

```
    プレイヤースコア        コンピュータースコア
           3                         2
    ┌─────────────────────────────────────┐
    │                 │                   │
    │  □              │              □   │
    │                 │                   │
    └─────────────────────────────────────┘
      画面の1/4の位置      画面の3/4の位置
```

**文字の中央揃え**

```python
text.get_width()  # 文字の幅を取得
SCREEN_WIDTH // 2 - text.get_width() // 2  # 中央の位置を計算
```

これで文字が画面の中央に表示されます。

---

## 完成！

おめでとうございます！🎉

あなたは10のステップを通して以下を学びました：

1. ✅ Pygameの基本的な使い方
2. ✅ ゲームループの仕組み
3. ✅ 図形の描画
4. ✅ キー入力の処理
5. ✅ 衝突判定
6. ✅ 簡単なAI
7. ✅ スコア管理
8. ✅ 文字表示
9. ✅ ゲームの状態管理

---

## 次の挑戦

### レベル1: 基本的な改造

1. **色を変える**
   - パドルやボールの色を変えてみよう
   - 背景色を変えてみよう

2. **サイズを変える**
   - パドルを大きく/小さくしてみよう
   - ボールを大きく/小さくしてみよう

3. **速度を変える**
   - パドルの動きを速く/遅くしてみよう
   - ボールの速度を変えてみよう

### レベル2: 機能追加

4. **ボールを速くしていく**
   - ボールがパドルに当たるたびに速くする
   ```python
   if 衝突:
       ball_dx = ball_dx * 1.1  # 10%速くする
   ```

5. **中央線を描く**
   - テニスコートみたいに中央に線を描く
   ```python
   for i in range(0, SCREEN_HEIGHT, 20):
       pygame.draw.rect(screen, WHITE, (SCREEN_WIDTH//2 - 2, i, 4, 10))
   ```

6. **難易度選択**
   - AIの速度を変えられるようにする
   - 勝利点数を変えられるようにする

### レベル3: 高度な改造

7. **効果音を追加**
   - ボールが当たったときに音を鳴らす
   - 得点したときに音を鳴らす

8. **2人対戦モード**
   - 右のパドルもキーボードで操作できるようにする
   - W/Sキーで操作とか

9. **パワーアップ**
   - ランダムにアイテムを出現させる
   - パドルが大きくなる/小さくなる
   - ボールが速くなる/遅くなる

10. **複数のボール**
    - 画面に2つ以上のボールを表示
    - リストを使って管理

---

## トラブルシューティング

### ボールが変な方向に飛ぶ

→ `ball_dx` と `ball_dy` の符号（+/-）を確認しましょう

### パドルが画面から消える

→ 境界チェック（`if player_y > 0` など）を確認しましょう

### スコアが表示されない

→ `str(player_score)` で文字列に変換しているか確認しましょう

### ゲームが速すぎる/遅すぎる

→ `clock.tick(FPS)` のFPS値を変更しましょう

---

## さらに学びたい人へ

### おすすめの学習リソース

- **Pygame公式ドキュメント**: https://www.pygame.org/docs/
- **他のゲームを作ってみる**:
  - テトリス
  - スネークゲーム
  - ブロック崩し
  - シューティングゲーム

### プログラミングの基礎を深める

- 変数と型
- 条件分岐（if文）
- ループ（for文、while文）
- リスト
- 関数
- クラス

これらを学ぶと、もっと複雑なゲームが作れるようになります！

---

楽しいゲーム作りを！🎮


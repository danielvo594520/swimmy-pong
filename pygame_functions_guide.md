# Pygame関数リファレンス - 初心者向け完全ガイド

このガイドでは、Pongゲームで使用するPygameの関数を分かりやすく解説します。

## 目次

1. [初期化・終了](#初期化終了)
2. [画面（ディスプレイ）](#画面ディスプレイ)
3. [色](#色)
4. [図形描画](#図形描画)
5. [文字表示](#文字表示)
6. [イベント処理](#イベント処理)
7. [キー入力](#キー入力)
8. [時間・FPS](#時間fps)

---

## 初期化・終了

### `pygame.init()`

**役割**: Pygameを使い始める準備をする

**使い方**:
```python
import pygame
pygame.init()  # 最初に必ず呼ぶ
```

**説明**:
- プログラムの一番最初に1回だけ実行します
- これを呼ばないと、他のPygame関数が使えません

---

### `pygame.quit()`

**役割**: Pygameを終了する

**使い方**:
```python
pygame.quit()  # プログラムの最後に呼ぶ
```

**説明**:
- プログラムの最後に1回実行します
- ゲームウィンドウを閉じるときに使います

---

## 画面（ディスプレイ）

### `pygame.display.set_mode((幅, 高さ))`

**役割**: ゲームウィンドウを作る

**使い方**:
```python
screen = pygame.display.set_mode((800, 600))
```

**説明**:
- `(800, 600)` は幅800ピクセル、高さ600ピクセルの意味
- `screen` という変数に画面を保存します
- この画面に絵を描いていきます

**例**:
```python
# 小さい画面
screen = pygame.display.set_mode((400, 300))

# 大きい画面
screen = pygame.display.set_mode((1280, 720))
```

---

### `pygame.display.set_caption("タイトル")`

**役割**: ウィンドウのタイトルを設定する

**使い方**:
```python
pygame.display.set_caption("Pong Game")
```

**説明**:
- ウィンドウの上部に表示されるタイトルを設定します
- 好きな文字列を設定できます

---

### `pygame.display.flip()`

**役割**: 描いた絵を画面に表示する

**使い方**:
```python
# 何か描く
pygame.draw.rect(screen, WHITE, (100, 100, 50, 50))

# 画面に表示
pygame.display.flip()
```

**説明**:
- `pygame.draw` などで描いた内容は、すぐには表示されません
- `flip()` を呼ぶことで、実際に画面に表示されます
- ゲームループの最後で毎回呼びます

**重要**: 描画 → `flip()` → 描画 → `flip()` の繰り返し

---

## 色

### 色の表現方法

**RGB（赤・緑・青）の3つの数値で色を表します**

```python
# (赤, 緑, 青) の順番
# 各色は 0〜255 の範囲

WHITE = (255, 255, 255)  # 白（全部最大）
BLACK = (0, 0, 0)        # 黒（全部ゼロ）
RED = (255, 0, 0)        # 赤
GREEN = (0, 255, 0)      # 緑
BLUE = (0, 0, 255)       # 青
YELLOW = (255, 255, 0)   # 黄色（赤+緑）
```

**色の混ぜ方**:
- 赤を強くすると赤っぽくなる
- 全部255にすると白
- 全部0にすると黒

**例**:
```python
# オレンジ（赤を強く、緑を少し）
ORANGE = (255, 165, 0)

# ピンク（赤と青）
PINK = (255, 192, 203)

# 灰色（全部同じ中間値）
GRAY = (128, 128, 128)
```

---

## 図形描画

### `screen.fill(色)`

**役割**: 画面全体を1つの色で塗りつぶす

**使い方**:
```python
BLACK = (0, 0, 0)
screen.fill(BLACK)  # 画面を黒で塗りつぶす
```

**説明**:
- 画面を指定した色で塗りつぶします
- ゲームループの最初に呼んで、前の絵を消します

**使い方の流れ**:
```python
while True:
    screen.fill(BLACK)  # 前の絵を消す
    # 新しい絵を描く
    pygame.display.flip()  # 表示
```

---

### `pygame.draw.rect(画面, 色, (x, y, 幅, 高さ))`

**役割**: 四角形を描く

**使い方**:
```python
WHITE = (255, 255, 255)
# x=100, y=200の位置に、幅50、高さ100の白い四角
pygame.draw.rect(screen, WHITE, (100, 200, 50, 100))
```

**パラメータ**:
- `screen`: どの画面に描くか
- `WHITE`: 何色で描くか
- `(100, 200, 50, 100)`: 位置とサイズ
  - x座標: 100
  - y座標: 200
  - 幅: 50
  - 高さ: 100

**座標の説明**:
```
(0, 0) が左上の角
───────────────→ x座標が増える（右へ）
│
│
│
↓
y座標が増える（下へ）
```

**例**:
```python
# 画面の左上に小さい四角
pygame.draw.rect(screen, RED, (0, 0, 20, 20))

# 画面の中央に大きい四角
pygame.draw.rect(screen, BLUE, (350, 250, 100, 100))

# 変数を使って
player_x = 100
player_y = 200
pygame.draw.rect(screen, WHITE, (player_x, player_y, 50, 100))
```

---

### `pygame.draw.circle(画面, 色, (中心x, 中心y), 半径)`

**役割**: 円を描く

**使い方**:
```python
# x=400, y=300の位置に、半径30の白い円
pygame.draw.circle(screen, WHITE, (400, 300), 30)
```

**例**:
```python
# ボールを描く
ball_x = 200
ball_y = 150
ball_radius = 10
pygame.draw.circle(screen, WHITE, (ball_x, ball_y), ball_radius)
```

---

## 文字表示

### `pygame.font.Font(フォント, サイズ)`

**役割**: 文字を表示するためのフォントを作る

**使い方**:
```python
# Noneは標準フォント、74はサイズ
font = pygame.font.Font(None, 74)
```

**説明**:
- `None` を指定すると、Pygameの標準フォントを使います
- 数値は文字の大きさです（大きいほど大きい文字）

**例**:
```python
# 大きい文字用
big_font = pygame.font.Font(None, 74)

# 小さい文字用
small_font = pygame.font.Font(None, 36)
```

---

### `font.render(文字列, True, 色)`

**役割**: 文字を画像として作る

**使い方**:
```python
font = pygame.font.Font(None, 74)
text = font.render("Hello", True, WHITE)
```

**パラメータ**:
- `"Hello"`: 表示したい文字
- `True`: アンチエイリアス（文字を滑らかにする）
- `WHITE`: 文字の色

**注意**: これだけでは画面に表示されません！次の`blit()`が必要です。

---

### `screen.blit(画像, (x, y))`

**役割**: 画像や文字を画面に配置する

**使い方**:
```python
# 文字を作る
text = font.render("Hello", True, WHITE)

# 画面の (100, 50) の位置に配置
screen.blit(text, (100, 50))
```

**文字表示の完全な例**:
```python
# ステップ1: フォントを作る
font = pygame.font.Font(None, 74)

# ステップ2: 文字を画像にする
text = font.render("Score: 5", True, WHITE)

# ステップ3: 画面に配置
screen.blit(text, (100, 50))

# ステップ4: 表示
pygame.display.flip()
```

**変数を使った例**:
```python
score = 10
# 数値を文字列に変換
score_text = font.render(str(score), True, WHITE)
screen.blit(score_text, (200, 50))
```

---

## イベント処理

### `pygame.event.get()`

**役割**: 起きたイベント（出来事）を取得する

**使い方**:
```python
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        # ウィンドウの×ボタンが押された
        running = False
```

**説明**:
- イベント = プレイヤーの操作やシステムの出来事
- 例: キーを押した、マウスをクリックした、ウィンドウを閉じようとした

**主なイベント**:
- `pygame.QUIT`: ウィンドウの×ボタンが押された
- `pygame.KEYDOWN`: キーが押された
- `pygame.KEYUP`: キーが離された

**完全な例**:
```python
running = True
while running:
    for event in pygame.event.get():
        # ×ボタンを押したら終了
        if event.type == pygame.QUIT:
            running = False
        
        # キーが押されたとき
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                print("スペースキーが押された！")
```

---

## キー入力

### `pygame.key.get_pressed()`

**役割**: 今どのキーが押されているかを調べる

**使い方**:
```python
keys = pygame.key.get_pressed()

if keys[pygame.K_UP]:
    print("上矢印が押されている")

if keys[pygame.K_DOWN]:
    print("下矢印が押されている")
```

**主なキー名**:
```python
pygame.K_UP      # 上矢印
pygame.K_DOWN    # 下矢印
pygame.K_LEFT    # 左矢印
pygame.K_RIGHT   # 右矢印
pygame.K_SPACE   # スペースキー
pygame.K_RETURN  # Enterキー
pygame.K_ESCAPE  # ESCキー

# アルファベット
pygame.K_a       # Aキー
pygame.K_w       # Wキー
pygame.K_s       # Sキー
pygame.K_d       # Dキー
```

**パドルを動かす例**:
```python
keys = pygame.key.get_pressed()

# 上矢印が押されていたら上に移動
if keys[pygame.K_UP]:
    player_y -= 5

# 下矢印が押されていたら下に移動
if keys[pygame.K_DOWN]:
    player_y += 5
```

---

### `event.type == pygame.KEYDOWN` と `get_pressed()` の違い

**`pygame.KEYDOWN`（イベント）**:
- キーが押された**瞬間**だけ反応
- 1回押したら1回だけ処理
- 使い道: メニュー選択、ジャンプ、一回だけ実行したい処理

```python
for event in pygame.event.get():
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
            # スペースを押した瞬間だけ実行
            jump()
```

**`get_pressed()`（状態）**:
- キーが押されて**いる間**ずっと反応
- 押し続けると連続で処理
- 使い道: キャラクターの移動、連続射撃

```python
keys = pygame.key.get_pressed()
if keys[pygame.K_RIGHT]:
    # 右キーを押している間ずっと実行
    player_x += 5
```

---

## 時間・FPS

### `pygame.time.Clock()`

**役割**: ゲームの速度を管理する時計を作る

**使い方**:
```python
clock = pygame.time.Clock()
```

**説明**:
- ゲームの速度を一定にするための時計
- これがないと、コンピューターの性能で速度が変わってしまいます

---

### `clock.tick(FPS)`

**役割**: ゲームの速度を制限する

**使い方**:
```python
FPS = 60  # 1秒間に60回
clock = pygame.time.Clock()

while running:
    # ゲームの処理
    
    clock.tick(FPS)  # 速度制限
```

**FPSとは**:
- Frames Per Second（1秒間のフレーム数）
- FPS = 60 → 1秒間に60回画面を更新
- FPS = 30 → 1秒間に30回画面を更新

**FPSの違い**:
```python
# 滑らかに動く（おすすめ）
clock.tick(60)

# 少しカクカク
clock.tick(30)

# 超高速
clock.tick(120)
```

---

## 実践例: すべてを使ったミニプログラム

```python
import pygame
import sys

# 初期化
pygame.init()

# 画面設定
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Pygame基本")

# 色の定義
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# 変数
x = 200
y = 150

# 時計
clock = pygame.time.Clock()

# メインループ
running = True
while running:
    # イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # キー入力
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= 3
    if keys[pygame.K_RIGHT]:
        x += 3
    if keys[pygame.K_UP]:
        y -= 3
    if keys[pygame.K_DOWN]:
        y += 3
    
    # 描画
    screen.fill(BLACK)  # 画面クリア
    pygame.draw.rect(screen, RED, (x, y, 30, 30))  # 四角を描く
    
    # 画面更新
    pygame.display.flip()
    clock.tick(60)

# 終了
pygame.quit()
sys.exit()
```

このプログラムは：
- 黒い画面に赤い四角を表示
- 矢印キーで四角を動かせる
- ×ボタンで終了

---

## まとめ：よく使う関数一覧

| 関数 | 役割 | 使用頻度 |
|------|------|---------|
| `pygame.init()` | Pygame開始 | ★★★ 最初に1回 |
| `pygame.display.set_mode()` | 画面作成 | ★★★ 最初に1回 |
| `screen.fill()` | 画面クリア | ★★★ 毎フレーム |
| `pygame.draw.rect()` | 四角描画 | ★★★ よく使う |
| `pygame.display.flip()` | 画面更新 | ★★★ 毎フレーム |
| `pygame.event.get()` | イベント取得 | ★★★ 毎フレーム |
| `pygame.key.get_pressed()` | キー状態 | ★★★ よく使う |
| `clock.tick()` | FPS制限 | ★★★ 毎フレーム |
| `font.render()` | 文字作成 | ★★☆ 必要なとき |
| `pygame.draw.circle()` | 円描画 | ★☆☆ たまに |

---

## 次のステップ

この関数ガイドを読んだら、[ステップバイステップガイド](step_by_step_guide.md)で実際にゲームを作ってみましょう！


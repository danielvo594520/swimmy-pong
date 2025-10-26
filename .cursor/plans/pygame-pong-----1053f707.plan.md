<!-- 1053f707-a270-435e-a68c-d6336cb45cd2 307b4085-e4d1-47e1-a7ca-08a1caf06341 -->
# Pygame Pongゲーム教材作成

## 実装内容

### 1. 完成版ゲームの作成（pong_game.py）

- Pygameの初期化とウィンドウ設定
- プレイヤーのパドル（上下矢印キーで操作）
- コンピューターのパドル（ボールを追跡するシンプルなAI）
- ボールの物理演算（移動、壁での跳ね返り、パドルでの跳ね返り）
- スコア表示システム
- ゲームオーバー/リスタート機能
- FPS制御とゲームループ

### 2. 学習用教材の作成

- **pong_game_template.py**: 10箇所の穴埋め問題版
  - 基礎的な部分（変数定義、条件分岐、座標計算など）を空欄化
  - コメントでヒントを提供
- **README.md**: ゲームの説明と使い方
  - 必要なライブラリのインストール方法
  - ゲームの操作方法
  - 学習の進め方
- **answers.md**: 穴埋め問題の回答集
  - 各問題の正解コードと解説

### 3. プロジェクト構成

```
swimmy-pong/
├── pong_game.py           # 完成版ゲーム
├── pong_game_template.py  # 穴埋め問題版
├── README.md              # 使い方ガイド
├── answers.md             # 回答集
└── requirements.txt       # 依存パッケージ
```

## 技術仕様

- Python 3.7以上
- Pygame 2.x
- 画面サイズ: 800x600
- FPS: 60
- シンプルで読みやすいコード構造

### To-dos

- [ ] 完成版のPongゲームを作成（pong_game.py）
- [ ] 穴埋め問題版を作成（pong_game_template.py）
- [ ] README.mdと answers.mdを作成
- [ ] requirements.txtを作成
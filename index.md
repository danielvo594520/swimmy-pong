# 📖 Pongゲーム学習教材 - 目次

## 🎯 初めての方へ

このプロジェクトは、中学生向けのPythonとPygameを使ったゲームプログラミング学習教材です。

**おすすめの学習順序：**

1. 📘 [README.md](README.md) - プロジェクト全体の説明を読む
2. 📗 [pygame_functions_guide.md](pygame_functions_guide.md) - Pygameの基本を学ぶ
3. 📕 [step_by_step_guide.md](step_by_step_guide.md) - ステップバイステップで作る
4. 🎮 完成版ゲームで遊ぶ

---

## 📚 教材ファイル一覧

### メインガイド

| ファイル | 説明 | 難易度 |
|---------|------|--------|
| [README.md](README.md) | プロジェクト全体の説明、インストール方法 | ⭐ 最初に読む |
| [pygame_functions_guide.md](pygame_functions_guide.md) | Pygameの関数の詳しい解説 | ⭐⭐ 辞書として使う |
| [step_by_step_guide.md](step_by_step_guide.md) | 10ステップで作るガイド | ⭐⭐⭐ メイン教材 |
| [answers.md](answers.md) | 穴埋め問題の答えと解説 | ⭐⭐ 参考資料 |

### ステップバイステップコード（10段階）

各ステップで1つずつ機能を追加していきます。

| ファイル | 内容 | 学習内容 |
|---------|------|---------|
| `step01_window.py` | 黒い画面を表示 | 基本的なゲームループ |
| `step02_paddle.py` | 白い四角を表示 | 図形の描画 |
| `step03_move.py` | 四角を動かす | キー入力の処理 |
| `step04_boundary.py` | 画面外に出ない | 境界チェック |
| `step05_ball.py` | ボールを追加 | 複数オブジェクトの管理 |
| `step06_ball_move.py` | ボールを動かす | 自動的な移動 |
| `step07_bounce.py` | 壁で跳ね返す | 衝突判定の基礎 |
| `step08_ai.py` | 相手のパドルを追加 | 簡単なAI |
| `step09_collision.py` | パドルで跳ね返す | 衝突判定の応用 |
| `step10_score.py` | スコアを追加 | 完成版！ |

### 完成版・練習用

| ファイル | 説明 |
|---------|------|
| `pong_game.py` | 完成版ゲーム（すぐに遊べる） |
| `pong_game_template.py` | 穴埋め問題版（10問） |

### 設定ファイル

| ファイル | 説明 |
|---------|------|
| `requirements.txt` | 必要なライブラリの一覧 |

---

## 🎓 学習方法別ガイド

### 📖 じっくり学びたい人

1. [pygame_functions_guide.md](pygame_functions_guide.md) を読んで、関数の使い方を理解する
2. [step_by_step_guide.md](step_by_step_guide.md) を見ながら進める
3. `step01_window.py` から順番に実行して、動作を確認
4. 理解できたら次のステップへ

**目安時間**: 3〜5時間

### 🚀 早く完成させたい人

1. [README.md](README.md) でざっくり概要を把握
2. `step10_score.py` を実行して完成形を見る
3. [step_by_step_guide.md](step_by_step_guide.md) で各ステップを確認
4. わからない関数は [pygame_functions_guide.md](pygame_functions_guide.md) で調べる

**目安時間**: 1〜2時間

### ✏️ 問題を解きたい人

1. [pong_game_template.py](pong_game_template.py) を開く
2. 10個の空欄 `________` を埋める
3. 実行して動作確認
4. [answers.md](answers.md) で答え合わせ

**目安時間**: 1時間

### 🎮 改造して遊びたい人

1. `pong_game.py` を実行して遊ぶ
2. コードを読んで理解する
3. 色やサイズを変えてみる
4. [step_by_step_guide.md](step_by_step_guide.md) の「次の挑戦」を試す

**目安時間**: 自由に！

---

## 🔍 よくある質問

### Q1: プログラミング初心者でも大丈夫？

**A**: 大丈夫です！この教材は中学生向けに作られています。Pythonの基礎（変数、if文、while文）を知っていれば理解できます。

### Q2: どのファイルから始めればいい？

**A**: [README.md](README.md) → [pygame_functions_guide.md](pygame_functions_guide.md) → [step_by_step_guide.md](step_by_step_guide.md) の順がおすすめです。

### Q3: エラーが出たらどうする？

**A**: エラーメッセージをよく読んで、何行目でエラーが出ているか確認しましょう。[pygame_functions_guide.md](pygame_functions_guide.md) の「トラブルシューティング」も参考にしてください。

### Q4: 完成した後は何をすればいい？

**A**: [step_by_step_guide.md](step_by_step_guide.md) の「次の挑戦」に発展課題があります。自分だけのオリジナルゲームを作ってみましょう！

---

## 📝 このプロジェクトで学べること

- ✅ Pygameの基本的な使い方
- ✅ ゲームループの仕組み
- ✅ 座標を使った図形の描画
- ✅ キーボード入力の処理
- ✅ 衝突判定のロジック
- ✅ 簡単なAIの作り方
- ✅ スコアの管理と表示
- ✅ ゲームの状態管理

---

## 🎉 完成したら

完成おめでとうございます！🎊

次のステップ：
1. 友達や家族に遊んでもらう
2. オリジナル機能を追加する
3. 他のゲームを作ってみる（テトリス、スネーク、シューティングなど）
4. もっと高度なゲームに挑戦する

---

## 📞 困ったときは

- [pygame_functions_guide.md](pygame_functions_guide.md) の関数リファレンスを見る
- [step_by_step_guide.md](step_by_step_guide.md) のトラブルシューティングを見る
- エラーメッセージをよく読む
- 先生や保護者の方に相談する

---

**楽しいプログラミング学習を！** 🚀


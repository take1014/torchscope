# torchscope

PyTorch モデル実行時の GPU の挙動、メモリ使用量、オペレーション実行を可視化する軽量トレーサー。
ユーザーがコードを囲むだけで、GPU 上で実際に何が起きているかを直感的に理解できることを目指す。

## Current Scope

まずは単一 GPU、eager mode、forward 中心の最小実装から始める。
MVP では、演算列、GPU メモリ変化、Profiler イベントを 1 つのタイムラインとして見られる状態を目標にする。

## TODO

### Project Setup

- [x] README の初版を作る
- [ ] パッケージ構成を決める
- [x] pyproject.toml を作る
- [ ] 開発用ツール方針を決める
- [x] サンプル実行環境を決める

### Core Tracing

- [ ] trace コンテキストマネージャーの API を定義する
- [ ] PyTorch 演算イベントを取る方法を決める
- [ ] 演算ごとの開始終了時刻を記録する
- [ ] 入出力テンソルの shape、dtype、device を記録する
- [ ] 呼び出し元情報を記録する

### GPU Memory

- [ ] allocated と reserved を両方記録する
- [ ] 各演算の前後でメモリ差分を取る
- [ ] peak memory を記録する
- [ ] OOM 時にも途中までの情報を残せる形を考える

### Profiler Integration

- [ ] torch.profiler 連携の最小実装を作る
- [ ] CPU イベントと GPU イベントを同一タイムラインに並べる
- [ ] PyTorch 演算と GPU カーネル群の対応付け方を決める
- [ ] CUDA 非同期実行によるズレの見せ方を決める

### Data Model

- [ ] 共通イベントスキーマを定義する
- [ ] Trace、OpEvent、MemoryEvent の責務を分ける
- [ ] JSON に落とせる形式で保存できるようにする
- [ ] 後方互換を意識した version フィールドを持たせる

### Visualization

- [ ] 最小の HTML レポートを出せるようにする
- [ ] タイムライン表示を作る
- [ ] メモリ推移グラフを作る
- [ ] 演算一覧テーブルを作る
- [ ] 演算クリック時の詳細ビューを作る

### MVP Definition

- [ ] 単一推論を可視化できる
- [ ] 1 step 学習を可視化できる
- [ ] どの演算でメモリが増えたか分かる
- [ ] CPU と GPU のズレが見える
- [ ] オーバーヘッドを測定する

### Later

- [ ] backward の見やすい表示
- [ ] 複数 stream 対応
- [ ] torch.compile 対応
- [ ] 分散学習対応
- [ ] カーネル単位の詳細分析

## Progress Log

### 2026-05-01

- [x] リポジトリ初期化
- [x] README に TODO を整理
- [x] Miniforge 用の environment.yml を追加
- [x] pyproject.toml を追加
- [ ] MVP スコープを固定

## Notes

- 最初から完全な GPU 内部可視化は狙わない
- まずは PyTorch 演算、メモリ変化、Profiler イベントの対応を見せる
- 演算レイヤーと GPU カーネルレイヤーは分けて扱う
# my-project

シンプルな電卓のサンプルプロジェクトです。Claude Code on the web の動作確認用に作成しました。

## 必要環境

- Python 3.10 以上

## セットアップ

```bash
pip install -r requirements.txt
```

## 使い方

```bash
python -m src.main 1 + 2     # => 3.0
python -m src.main 10 / 4    # => 2.5
```

対応している演算子: `+` `-` `*`（`x`）`/`

## ディレクトリ構成

```
my-project/
├── src/
│   ├── calculator.py   # 計算ロジック
│   └── main.py         # CLI エントリーポイント
├── tests/
│   └── test_calculator.py
├── requirements.txt
└── README.md
```

## テスト

```bash
pytest
```

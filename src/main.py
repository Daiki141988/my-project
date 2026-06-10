"""コマンドラインから電卓を実行するエントリーポイント。

使い方:
    python -m src.main 1 + 2
    python -m src.main 10 / 4
"""

import sys

from src.calculator import add, divide, multiply, subtract

OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "x": multiply,
    "/": divide,
}


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("使い方: python -m src.main <数値> <演算子> <数値>")
        print("例:     python -m src.main 1 + 2")
        return 1

    a_str, op, b_str = argv
    if op not in OPERATIONS:
        print(f"未対応の演算子です: {op}（対応: + - * /）")
        return 1

    try:
        a, b = float(a_str), float(b_str)
    except ValueError:
        print("数値を入力してください。")
        return 1

    try:
        result = OPERATIONS[op](a, b)
    except ValueError as e:
        print(f"エラー: {e}")
        return 1

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

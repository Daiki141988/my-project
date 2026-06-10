"""シンプルな電卓モジュール。"""


def add(a: float, b: float) -> float:
    """2つの数を足す。"""
    return a + b


def subtract(a: float, b: float) -> float:
    """a から b を引く。"""
    return a - b


def multiply(a: float, b: float) -> float:
    """2つの数を掛ける。"""
    return a * b


def divide(a: float, b: float) -> float:
    """a を b で割る。b が 0 の場合は ValueError を送出する。"""
    if b == 0:
        raise ValueError("0 で割ることはできません")
    return a / b

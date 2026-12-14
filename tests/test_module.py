from src.module import foo


def tset_foo_1():
    assert foo(1, 2) == 3
    assert foo(0 ,0) == 0
    
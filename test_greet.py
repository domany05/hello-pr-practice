from greet import greet


def test_greet_with_name():
    assert greet("World") == "Hello, World!"


def test_greet_with_empty_name_defaults_to_there():
    assert greet("") == "Hello, there!"

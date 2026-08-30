import argparse


def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    if not name:
        name = "there"
    return f"Hello, {name}!"


def main() -> None:
    parser = argparse.ArgumentParser(description="Print a friendly greeting.")
    parser.add_argument("--name", default="", help="Name to greet")
    args = parser.parse_args()
    print(greet(args.name))


if __name__ == "__main__":
    main()

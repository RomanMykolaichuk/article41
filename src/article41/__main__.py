"""Print scaffold status without generating experimental results."""
from article41 import __version__


def main() -> None:
    print(f"ARTICLE41 {__version__}: scaffold ready; no experimental results")


if __name__ == "__main__":
    main()

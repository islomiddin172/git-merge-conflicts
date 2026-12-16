from config import describe


def validate(name: str) -> bool:
    return bool(name.strip())


def main():
    print(describe())
    print("приложение запущено")


if __name__ == "__main__":
    main()

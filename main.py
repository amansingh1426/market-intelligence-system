from src.core import BrowserInitializationError


def main():
    try:
        raise BrowserInitializationError(
            "Chrome could not be initialized."
        )

    except BrowserInitializationError as error:
        print(f"SUCCESS: {error}")


if __name__ == "__main__":
    main()
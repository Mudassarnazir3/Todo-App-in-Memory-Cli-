"""Task CRUD Operations - Main entry point."""

from src.cli.menu import main_loop


def main():
    """Application entry point."""
    try:
        main_loop()
    except KeyboardInterrupt:
        print("\n\nGoodbye! Your tasks will not be saved.")
    except Exception as e:
        print(f"\n\n❌ An unexpected error occurred: {e}")
        print("Exiting application.")


if __name__ == '__main__':
    main()

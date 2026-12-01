def run(tracker):
    """Run the command-line menu for the watchlist."""
    while True:
        print("\n1. Add a movie")
        print("0. Quit")
        choice = input("Choice: ").strip()
        if choice == "1":
            title = input("Title: ").strip()
            genre = input("Genre: ").strip()
            year = int(input("Release year: ").strip())
            movie = tracker.add_movie(title, genre, year)
            print(f"Added: {movie.title} (id={movie.id})")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

# Vinyl Database Coursework (Edexcel iGCSE level)
# Stores albums in a text file and allows adding + searching.

count = 0
FILENAME = "albums.txt"


def load_albums(filename):
    global count
    """Load album records from a file into a list of dictionaries."""
    albums = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                if count <= 100:
                    parts = line.split(",")
                if len(parts) != 4:
                    # Skip badly formatted lines (simple protection)
                    continue

                title = parts[0].strip()
                artist = parts[1].strip()

                # Convert year safely
                try:
                    year = int(parts[2].strip())
                except ValueError:
                    continue

                genre = parts[3].strip()

                album = {
                    "title": title,
                    "artist": artist,
                    "year": year,
                    "genre": genre
                }
                albums.append(album)
                count = count + 1
    except FileNotFoundError:
        # If file doesn't exist yet, start with an empty database
        pass

    return albums


def save_album(filename, album):
    """Append one album record to the file."""
    with open(filename, "a", encoding="utf-8") as file:
        # Save in a simple CSV format: title,artist,year,genre
        file.write(f"{album['title']},{album['artist']},{album['year']},{album['genre']}\n")


def get_integer(prompt):
    """Get an integer from the user (simple validation loop)."""
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Please enter a valid whole number.")


def add_album(albums):
    global count
    """Ask the user for album details, add to list, and save to file."""
    print("\nAdd a new album")
    title = input("Enter album title: ").strip()
    artist = input("Enter artist name: ").strip()
    year = get_integer("Enter year of release: ")
    genre = input("Enter genre: ").strip()

    album = {
        "title": title,
        "artist": artist,
        "year": year,
        "genre": genre
    }

    albums.append(album)
    save_album(FILENAME, album)
    count = count + 1
    print("Album saved.\n")

def search_by_title(albums):
    """Search for albums by title (case-insensitive)."""
    print("\nSearch for an album")
    search_title = input("Enter album title to search for: ").strip().lower()

    found_any = False
    for album in albums:
        if album["title"].lower() == search_title:
            print("\nAlbum found:")
            print("Title:", album["title"])
            print("Artist:", album["artist"])
            print("Year:", album["year"])
            print("Genre:", album["genre"])
            found_any = True

    if not found_any:
        print("Album not found.\n")


def show_menu():
    print("Vinyl Database")
    print("1. Add new album")
    print("2. Search album by title")
    print("3. Quit")


def main():
    albums = load_albums(FILENAME)

    while True:
        show_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            if count <= 100:
                add_album(albums)
            else:
                print("Sorry, you've already entered the maximum amount of albums.")
        elif choice == "2":
            search_by_title(albums)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2 or 3.\n")


if __name__ == "__main__":
    main()


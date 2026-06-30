# Simple Recommendation System

print("=== Simple Recommendation System ===")

while True:
    choice = input("\nEnter your interest (movies, books, music, sports) or 'exit' to quit: ").lower()

    if choice == "exit":
        print("Thank you for using the Recommendation System!")
        break

    elif choice == "movies":
        print("Recommended Movies:")
        print("- Inception")
        print("- Interstellar")
        print("- The Dark Knight")

    elif choice == "books":
        print("Recommended Books:")
        print("- Atomic Habits")
        print("- The Alchemist")
        print("- Harry Potter")

    elif choice == "music":
        print("Recommended Music:")
        print("- Pop")
        print("- Rock")
        print("- Classical")

    elif choice == "sports":
        print("Recommended Sports:")
        print("- Cricket")
        print("- Football")
        print("- Tennis")

    else:
        print("Sorry! No recommendations available for that interest.")
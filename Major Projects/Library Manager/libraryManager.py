from library_books import library_books
from datetime import datetime, timedelta

# -------- Level 1 --------
# TODO: Create a function to view all books that are currently available
# Output should include book ID, title, and author

# Display ID, author, and title of available books
def displayAvailableBooks():
    
    # Loops through the library
    for book in library_books:

        # If the book is available
        if book["available"] == True:
            print(f"- ID: {book["id"]}")
            print(f"- Title: {book["title"]}")
            print(f"- Author: {book["author"]}")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# -------- Level 2 --------
# TODO: Create a function to search books by author OR genre
# Search should be case-insensitive
# Return a list of matching books

# Searches through the library by author/genre
def search():

    # Asks for target
    type = str(input("Do you want to search by author or by genre? "))
    query = str(input("What author/genre are you searching for? "))
    
    # Normalizes the case so it is case-insensitive
    type = type.lower()

    # Goes through the library to return all desired entries
    for book in library_books:
        
        # If the desired attribute has the search term
        if book[type] == query:
            print(f"- ID: {book["id"]}")
            print(f"- Title: {book["title"]}")
            print(f"- Availability: {book["available"]}")
            print(f"- Due date: {book["due_date"]}")
            print(f"- Checkouts: {book["checkouts"]}")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
    print("There are no books under your search term. ")

# -------- Level 3 --------
# TODO: Create a function to checkout a book by ID
# If the book is available:
#   - Mark it unavailable
#   - Set the due_date to 2 weeks from today
#   - Increment the checkouts counter
# If it is not available:
#   - Print a message saying it's already checked out

# Checks a book out
def checkoutBook():
    id = str(input("Enter the ID of the book you want to check out: "))

    # Checks through the library to match the given ID  
    for book in library_books:

        # If the selected ID matches the given ID
        if book["id"] == id:

            # If the book is available to be checked out
            if book["available"]:
                book["available"] = False
                book["due_date"] = (datetime.now() + timedelta(weeks=2)).strftime("%B %d, %Y")
                book["checkouts"] += 1
                print(f"You have checked out {book["title"]} by {book["author"]}. You need to return this book by {book["due_date"]}.")
                return
            
            # If the book is already checked out
            else:
                print(f"{book["title"]} is already checked out.")
            return
    
    # If the given ID doesn't exist in the library
    print(f"No book with {id} exists in our library.")

# -------- Level 4 --------
# TODO: Create a function to return a book by ID
# Set its availability to True and clear the due_date

# Returns a book back
def returnBook():
    id = str(input("What book are you returning? "))

    for book in library_books:
        if book["id"] == id:

            # If the book was checked out
            if not book["available"]:
                book["available"] = True
                book["due_date"] = None
                print(f"Thank you for returning {book["title"]}")
            
            # If the book wasn't checked out
            else:
                print(f"{book["title"]} was not checked out.")
            return
    
    # If the given ID is invalid
    print(f"No book with {id} exists in our library")

returnBook()
# TODO: Create a function to list all overdue books
# A book is overdue if its due_date is before today AND it is still checked out

# Shows all the overdue books
def viewOverdueBooks():
    overdueBooks = []
    print("\n Overdue Books")
    today = datetime.now().date()
    print(f" Today's date: {today}")

    # Collects overdue books
    for book in library_books:
        if book["due_date"] and not book["available"]:
            dueDate = datetime.strptime(book["due_date"], "%Y-%m-%d").date()
            if dueDate < today:
                overdue = (today - dueDate).days
                overdueBooks.append((book, overdue))

    # Prints each book by title, author, due date and overdue time   
    if overdueBooks:
        for book, overdue in overdueBooks:
            print(f"{book["title"]} by {book["author"]}")
            if overdue == 1:
                print(print(f"- Due: {book["due_date"]}. {overdue} day overdue."))
            else: 
                print(f"- Due: {book["due_date"]}. {overdue} days overdue.")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
    else:
        print("No books are overdue")

# -------- Level 5 --------
# TODO: Convert your data into a Book class with methods like checkout() and return_book()
# TODO: Add a simple menu that allows the user to choose different options like view, search, checkout, return, etc.

# -------- Optional Advanced Features --------
# You can implement these to move into Tier 4:
# - Add a new book (via input) to the catalog
# - Sort and display the top 3 most checked-out books
# - Partial title/author search
# - Save/load catalog to file (CSV or JSON)
# - Anything else you want to build on top of the system!

if __name__ == "__main__":
    # You can use this space to test your functions
    pass

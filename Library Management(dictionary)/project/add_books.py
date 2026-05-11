from utils import library_data

def add():

    book_id = input("Enter book ID: ").strip().upper()

    library_data[book_id] = {
        "name": book_id,
        "issued": False
    }

    print("Book added successfully")

    
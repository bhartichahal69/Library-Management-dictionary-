from utils import library_data


def return_book():
    book_id = input("Enter book ID: ").strip().upper()
    if book_id in library_data:
        if library_data[book_id]["issued"]:
            library_data[book_id]["issued"] = False

            print("Book returned")
        else:
            print("Book was not issued")
    else:
        print("Book to hai ye koni! Nikal... ")

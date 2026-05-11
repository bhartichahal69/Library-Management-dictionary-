from utils import library_data


def issue():
    book_id = input("Enter book ID: ").strip().upper()
    
    if book_id in library_data:
        if not library_data[book_id]["issued"]:
            library_data[book_id]["issued"] = True
            
            print("Book assigned successfully")
        else:
            print("Already Issued")
    else:
        print("Book not available")
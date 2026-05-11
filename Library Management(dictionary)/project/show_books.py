from utils import library_data
def show():
    if not library_data:
        print("No books available")
        return
    for book_id, details in library_data.items():
        status = "Issued" if details["issued"] else "Available"
        print(f"{book_id}:{details['name']} - {status}")
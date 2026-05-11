from add_books import add
from issue_book import issue
from show_books import show
from return_book import return_book
def library():
    while True:
        print("\n 1. Add Book")
        print("\n2. Show Book")
        print("\n3. Issue Book")
        print("\n4. Return Book")
        print("\n5. Exit")
        choice = int(input("Enter your choice: ").strip())
        
        if choice == 1:   
            add()
        elif choice == 2: 
            show()
        elif choice == 3: 
            issue()
        elif choice == 4: 
            return_book()
        elif choice == 5:
            print("Thank you")
            break
        else:
            print("Invalid choice")
            
library()
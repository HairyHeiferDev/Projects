
DATA_FILE = open("librarylist/book.txt")
TITLE_LEN = int(30)
AUTHOR_LEN = int(30)
BOOK_ID = int(5)
YEAR = int(4)









def menu():
    print("=== MENU ===")
    print("1. add a book")
    print("2. delete a book ")
    print("3. display all books")
    print("4. search by ID ")
    print("5.Update book")
    print("6.Exit")
    
#helper Functions#
def get_bookID():
    book_id = input("what is the book id?: ")
    while [book_id].isdigit() and len(book_id) <= 5:
        if book_id == 5:
            pass
        else:
            print("please try again!")
            input("invalid Book Id needs to have 5 digits only")
        
        valid_BookID = book_id
    
    return valid_BookID

def get_title():
    title = input("what is the book title?: ")
    while [title].isalnum and 0 <= len(title) <= 30:
        if title > 30:
            print("title to long 30 characters only try again")
            input("Title of book:")
        else:
            pass
        
    valid_title = title
    return valid_title

def get_year():
    pub_year = input("what year was this book published: ")
    while [pub_year].isdigit() and len(pub_year) <= YEAR:
        if pub_year == 4:
            pass
        else:
            pub_year
    valid_year = pub_year
    return valid_year
        
def get_author():
    Author = input("what is the Author's name?: ")
    while [Author].isalpha() and  0 <= len(Author) <= AUTHOR_LEN:
        if Author >= AUTHOR_LEN:
            print("invalid Author name is too long has to be up to 30 characters")
            Author
        else:
            pass
        
        valid_author = Author
    return valid_author
            

# add function 
def add_book():
 get_bookID()
 get_author()
 get_title()
 get_year()
with open(DATA_FILE,"a", encoding="utf-8") as 
return




def display_all_books():
  
    return

def delete_book():
    return
    
    
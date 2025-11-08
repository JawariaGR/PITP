import json
import os
   
        
class Staff:   
    def __init__(self,name,book_FILE = "database/book.json"  ):
        self.name = name
        self.book_file = book_FILE



    def load_data(self):
        if os.path.exists(self.book_file):
         with open(self.book_file, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {"books": []}
        else:
         return {"books": []}

    def save_data(self,book):
     with open(self.book_file, "w") as f:
        json.dump(book, f, indent=4)

    def add_book(self,title,author,publisher,year,volume):
        library = self.load_data()
        list_book = library.get("books",[])
        new_book = {
        "title":title,
        "author":author,
        "publisher":publisher,
        "year":year,
        "volume":volume
        }

        for b in list_book:
            if b["title"].lower() == title.lower():
                print(f"{title} is already exit")
                return

        list_book.append(new_book)
        self.save_data(library)
        print(f"{title} book Added Successfully")


    def delete_book(self,title,author):
        library = self.load_data()
        list_book = library.get("books",[])
        found = False

        for i,book in enumerate(list_book):
            if book["title"].lower() == title.lower() and book["author"].lower() == author.lower():
                list_book.pop(i)
                found = True
                break 
        if found:
            self.save_data(library)
            print(f"Deleted '{title}' from the library.")  
        else:
            print(f"No book found with the title '{title}'.")      

    def view_book(self):
       books = self.load_data()
       list_book = books.get("books",[])

       for i,b in enumerate(list_book):
          print(f"{i}. {b["title"]} by {b["author"]}")                
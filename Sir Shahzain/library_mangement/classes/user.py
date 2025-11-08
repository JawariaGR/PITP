import json 
import os

   

class User:
    def __init__(self,name,book_path = "database/book.json"):
       self.book_path = book_path
       self.name = name
       
    
    def load_data(self):
      if os.path.exists(self.book_path):
        with open(self.book_path,"r") as f:
         return json.load(f) 
      else:
         return {"books":[]} 
      

    def borrow_book(self,title,author):
        library = self.load_data()
        books = library.get("books", [])
        found = False
        for book in books:
            if book["title"].lower() == title.lower() and book["author"].lower() == author.lower():
                print("Successful borrow!")
                found = True
                break
        if not found:
          print(" Book not found.")  
  
    def view_book(self):
     library = self.load_data()
     books = library.get("books", [])
    
     if not books:
         print("No Book Found")

     for i , book in enumerate(books, start=1):
         print(f"{i}. {book['title']} by {book['author']} ({book['year']})")



from classes.auth import AuthManager
from classes.staff import Staff
from classes.user import User

def main():
    auth = AuthManager()
    role,username = auth.login()

    if role =="staff":
        staff = Staff(username)
        while True:
         print("\n 1. Add Book")
         print("2. Delete Book")
         print("3. View All Book") 
         print("4.Log Out")

         choice = int(input("Enter The choice:- "))

         if choice == 1:
            staff.add_book(
               title=input("Enter The Book Name:- "),
               author=input("Enter Book Author Name:- "),
               publisher=input("Enter The Publisher Name:- "),
               year=input("Enter The Publish Book Year:-"),
               volume=input("Enter The Vol if it's Only One Part then right ZERO(0):-")
            )
         elif choice == 2:
            staff.delete_book(
               title=input("Enter The Book Name:- "),
               author=input("Enter The Author Name:- ")
            )

         elif choice == 3:
           staff.view_book()

         elif choice == 4 :
            print("Good Bye") 
            break
         else:
            print("Invaild Option")


    elif role == "user":
       user = User(username)
       while True:
         print("\n1. Borrow Book")
         print("2. View All Book") 
         print("3.Log Out")

         choice = int(input("Enter Your Choice:- "))

         if choice == 1:
            user.borrow_book(
               title=input("Enter The Book Name:- "),
               author=input("Enter The Book Author Name:- ")
            )

         elif choice == 2:
            user.view_book()

         elif choice == 3:
            print("Good Bye") 
            break 
         else:
            print("Invaild Option")    
       

if __name__ == "__main__":
   main()

            
        




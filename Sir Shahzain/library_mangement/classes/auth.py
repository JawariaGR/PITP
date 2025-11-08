import json 
import os 

class AuthManager:
    def __init__(self,staff_path="database/staff.json",user_path="database/user.json"):
        self.staff_file = (staff_path)
        self.user_file = (user_path)
    
    def load_data(self,file_path):
     if os.path.exists(file_path):
         with open(file_path,"r") as f:
           return json.load(f) 
     else:
        return []

    def login(self):

        username=input("Enter Your User Name:-")
        password=input("Enter Your User Password:-")
       


        staff_data = self.load_data(self.staff_file)

        for staff in staff_data:
           if staff["staffname"] == username and staff["staffpassword"] == password:  
            print("You Have Successful Login")
            return "staff", username
         
        user_data = self.load_data(self.user_file) 
        for user in user_data:
           if user["username"] == username and user["userpassword"] == password:
              print("You Have Successful login")
              return "user", username
           
        
        print("Wrong username and password")
        return None,None


        
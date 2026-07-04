class Student:
    student=[]
    
    def add(self): 
       self.name=input("Enter your name")
       self.student.append(self.name)

       with open("Student_Management.txt","a") as file:
           file.write(self.name+"\n")
       

    def  display(self):
        print("Viewing the students:",self.student)   


    def search_student(self):
       self.name=input("Enter what you want to search")
       if self.name in self.student:
             print("Found",self.name)
       else:
             print(" Unknown name, Not Found")


    def delete(self):
       self.name_to_remove=input("Enter the name u want to  delete")
    
       if  self.name_to_remove in self.student:
             self.student.remove(self.name_to_remove)
             print("Element deleted successfully")
       else:
          print("Cannot delete,element not found")
               

    def update(self):
       self.old_element=input("Enter the name u want to update")
       self.new_element=input("Enter new element")
    
       if self.old_element in self.student:
          self.position=self.student.index(self.old_element)

          self.student[self.position]=self.new_element
          print("Updated the name successfully",self.student)
       else:
           print("Student not found")  
       
             
s=Student()      

while True:
 
 print("1.Add Student")
 print("2.View Student")
 print("3.Search")
 print("4.Delete")
 print("5.Update")
 print("6.Exit")

 choice=int(input("Enter ur choice1/2/3/4/5/6"))
 
 if choice==1:
     s.add()
    
 if choice==2:
     s.display()
    
 if  choice ==3:
     s.search_student()  

 if choice==4:
    s.delete()

 if choice==5:
    s.update()

 if choice==6:
    print("Exiting the program")    
    break



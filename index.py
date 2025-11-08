#contact base management


class contact_base_management():
    def __init__(self):
        self.contacts={}
    
    def  add_contact(self):
        self.name=input("enter your name")
        self.mobileno=int(input("enter your mobile no"))
        self.email=input("enter your email")
        self.contacts[self.name]={"mobileno":self.mobileno,"email":self.email}
        print("contact added sucessfully")
        print(self.contacts)
    def update_contact(self):
       name1=input("enter your name")
       if name1 in self.contacts:
           self.mobileno=int(input("enter your new mobile no:"))
           self.email=input("enter your new mail")
           self.contacts[name1]={"mobileno":self.mobileno,"email":self.email}
           print("contact updated succefully")
       else:
           print("contact not found")
       print(self.contacts)
    def list_of_contacts(self):
       if not self.contacts:
           print("not available")
       else:
           for name,inf in self.contacts.items():
               print(f"{name},mobileno:{inf["mobileno"]},email:{inf["email"]}")
    def delete_contact(self):
        name2=input("enter your name")
        if name2 in self.contacts:
            del self.contacts[name2]
            print("contact deleted succesfully")
        else:
           print("contact is not in list")
                     
c=contact_base_management()
c.add_contact()
while True:
    option=int(input("enter your option 1.add_contact 2.update_contact 3.list_of_contacts 4.delete_contact"))
    if option==1:
        c.add_contact()
    if option==2:
        c.update_contact()
    if option==3:
        c.list_of_contacts()
    if option==4:
        c.delete_contact()
    
   

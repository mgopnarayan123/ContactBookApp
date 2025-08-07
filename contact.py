
# intialize dictionary
contacts={}

while True:
    print("Contact Management System")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. search Contact")
    print("6. Count Contact")
    print("7. Exit")


    choice=int(input("Enter your choice: "))
    if choice==1:
        name=input("Enter Your Name =")
        if name in  contacts:
            print("Contact already exists!")
        else:
            age=int(input("Enter Your Age ="))
            email=input("Enter Your Email =")
            mobile=input("Enter Your Mobile =")
            contacts[name]={"age":age,"email":email,"mobile":mobile}
            print(f"Contact name {name} added successfully!")
    
    elif choice==2:
        name=input("Enter Contact name to view =")
        if name in contacts:
            contact=contacts[name]
            print(f"Name:{name},Age:{age},Email:{email},Mobile Number:{mobile}")
        else:
            print("Contact Not Found")

    elif choice==3:
        name=input("Enter Contact name to update =")
        if name in contacts:
            age=int(input("Enter Updated Age="))
            email=input("Enter Updated Email=")
            mobile=input("Enter Updated Mobile=")
            contacts[name]={"age":age,"email":email,"mobile":mobile}
            print(f"Contact name {name} updated successfully!")
        else:
            print("Contact Not Found")

    elif choice==4:
        name=input("Enter Contact name to delete=")
        if name in contacts:
            del contacts[name]
            print(f"Contact name {name} deleted successfully!")
        else:
            print("Contact Not Found")

    elif choice==5:
        search_name=input("Enter contact name to search=")
        found=False
        for name,contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found--> Name:{name},Age:{age},Email:{email},Mobile Number:{mobile}")
        if not found:
            print("Contact Not Found")
    
    elif choice==6:
        print(f"Total Contacts: {len(contacts)}")


    elif choice==7:
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")







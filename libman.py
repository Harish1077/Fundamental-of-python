class Student:
    def __init__(self, name, age, reg_no):
        self.name = name
        self.age = age  
        self.reg_no = reg_no
        self.borrowed_books = []

class Books:
    def __init__(self, title, author, genre):
        self.title = title
        self.author = author
        self.genre = genre
        self.availability = True

class Library:
    def __init__(self):
        self.students = []
        self.books = []
        self.load_books()

    def load_books(self):
        self.books.append(Books("Python Basics", "Guido", "Programming"))
        self.books.append(Books("Data Structures", "Narasimha", "CS"))
        self.books.append(Books("Algorithms", "CLRS", "CS"))
        self.books.append(Books("Machine Learning", "Andrew Ng", "AI"))
        self.books.append(Books("Operating Systems", "Galvin", "CS"))
        self.books.append(Books("Computer Networks", "Tanenbaum", "CS"))
        self.books.append(Books("Database Systems", "Korth", "DBMS"))
        self.books.append(Books("Cyber Security", "Stallings", "Security"))
        self.books.append(Books("Web Development", "Duckett", "Web"))
        self.books.append(Books("Artificial Intelligence", "Russell", "AI"))

    def add_student(self):
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        reg_no = int(input("Enter registration number: "))
        self.students.append(Student(name, age, reg_no))
        print("Student added")

    def display_books(self):
        for b in self.books:
            status = "Available" if b.availability else "Not Available"
            print(b.title, "-", b.author, "-", status)

    def issue_book(self):
        reg_no = int(input("Enter registration number: "))
        title = input("Enter book title: ")

        student = None
        book = None

        for s in self.students:
            if s.reg_no == reg_no:
                student = s
                break

        for b in self.books:
            if b.title == title and b.availability:
                book = b
                break

        if student and book:
            book.availability = False
            student.borrowed_books.append(title)
            print("Book issued successfully")
        else:
            print("Issue failed")

    def return_book(self):
        reg_no = int(input("Enter registration number: "))
        title = input("Enter book title: ")

        for s in self.students:
            if s.reg_no == reg_no and title in s.borrowed_books:
                s.borrowed_books.remove(title)
                for b in self.books:
                    if b.title == title:
                        b.availability = True
                        print("Book returned successfully")
                        return
        print("Return failed")


lib = Library()

while True:
    print("\n1.Add Student")
    print("2.Display Books")
    print("3.Issue Book")
    print("4.Return Book")
    print("5.Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        lib.add_student()
    elif choice == 2:
        lib.display_books()
    elif choice == 3:
        lib.issue_book()
    elif choice == 4:
        lib.return_book()
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice")

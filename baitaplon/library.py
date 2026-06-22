from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self):
        book_id = input("Enter book id: ")
        title = input("Enter title: ")
        author = input("Enter author: ")
        while True:
            try:
                quantity = int(input("Enter quantity: "))
                if quantity < 0:
                    raise ValueError
                break
            except ValueError:
                print("Quantity must be >= 0")
        book = Book(book_id, title, author, quantity)
        self.books.append(book)
        print("Add book successfully!")

    def view_books(self):
        if not self.books:
            print("Book list is empty")
            return
        for book in self.books:
            book.show_info()

    def search_book(self):
        book_id = input("Enter book id: ")
        for book in self.books:
            if book.id == book_id:
                print("Book found")
                book.show_info()
                return
        print("Book not found")

    def delete_book(self):
        book_id = input("Enter book id: ")
        for book in self.books:
            if book.id == book_id:
                self.books.remove(book)
                print("Delete successfully")
                return
        print("Book not found")

    def add_student(self):
        student_id = input("Enter student id: ")
        name = input("Enter name: ")
        class_name = input("Enter class: ")
        student = Student(student_id, name, class_name)
        self.students.append(student)

        print("Add student successfully!")
        
    def view_students(self):
        if not self.students:
            print("Student list is empty")
            return
        for student in self.students:
            student.show_info()

    def search_student(self):
        student_id = input("Enter student id: ")
        for student in self.students:
            if student.id == student_id:
                print("Student found")
                student.show_info()
                return
        print("Student not found")

    def delete_student(self):
        student_id = input("Enter student id: ")
        for student in self.students:
            if student.id == student_id:
                self.students.remove(student)
                print("Delete successfully")
                return
        print("Student not found")

    def borrow_book(self):
        student_id = input("Enter student id: ")
        book_id = input("Enter book id: ")
        student_found = False
        for student in self.students:
            if student.id == student_id:
                student_found = True
                break
        if not student_found:
            print("Student not found")
            return
        for book in self.books:
            if book.id == book_id:
                if book.borrow_book():
                    print("Borrow successfully")
                else:
                    print("Book out of stock")
                return
        print("Book not found")

    def return_book(self):
        book_id = input("Enter book id: ")

        for book in self.books:
            if book.id == book_id:
                book.return_book()
                print("Return successfully")
                return
        print("Book not found")
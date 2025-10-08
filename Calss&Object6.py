#Example-5

'''Create a class Book with attributes title, author, and pages.

Create multiple objects (books) and store them in a list.

Write a method to print all book details.'''


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def Display_BookDetails(self):
        return self.title, self.author, self.pages


Book1 = Book("M1","Naveen","120")
Book2 = Book("M2", "Rahul", "300")
Book3 = Book("M3", "Vikhil", "100")
Book4 = Book("M4", "Abhi", "500")

B= [Book1, Book2, Book3, Book4]

for i in B:
    print(i.title, i.author, i.pages)





#Book1.Display_BookDetails()
#Book2.Display_BookDetails()

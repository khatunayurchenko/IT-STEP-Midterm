# ==========================================
# IT STEP - Python Midterm Project
# Part 2 - Book Management System
# ==========================================


# წიგნის კლასის შექმნა
class Book:

    # კონსტრუქტორი
    def __init__(self, title: str, author: str, year: int):

        self.title = title
        self.author = author
        self.year = year

    # Getter - წიგნის სათაურის მიღება
    @property
    def title(self) -> str:
        return self.__title

    # Setter - სათაურის ვალიდაცია
    @title.setter
    def title(self, value: str):
        if not value.strip():
            raise ValueError("Title cannot be empty.")

        self.__title = value.strip()

    # Getter - ავტორის მიღება
    @property
    def author(self) -> str:
        return self.__author

    # Setter - ავტორის ვალიდაცია
    @author.setter
    def author(self, value: str):
        if not value.strip():
            raise ValueError("Author cannot be empty.")

        self.__author = value.strip()

    # Getter - გამოცემის წლის მიღება
    @property
    def year(self) -> int:
        return self.__year

    # Setter - გამოცემის წლის ვალიდაცია
    @year.setter
    def year(self, value: int):
        if value <= 0:
            raise ValueError("Year must be a positive number.")

        self.__year = value

    # წიგნის ინფორმაციის დაბრუნების მეთოდი
    def display_info(self) -> str:
        return f"Title: {self.title} | Author: {self.author} | Year: {self.year}"


# შვილობილი კლასი - ელექტრონული წიგნი
# Inheritance - მემკვიდრეობა
class EBook(Book):

    # Polymorphism - მეთოდის გადაფარვა
    def display_info(self) -> str:
        return super().display_info() + " | Type: EBook"

# წიგნების მართვის კლასის შექმნა
class BookManager:

    # კონსტრუქტორი - წიგნების ცარიელი სიის შექმნა
    def __init__(self):
        self.books = []

    # ახალი წიგნის დამატების მეთოდი
    def add_book(self, book: Book) -> None:
        self.books.append(book)
        print("Book added successfully!")

    # ყველა წიგნის ჩვენების მეთოდი
    def show_books(self) -> None:

        # ვამოწმებთ, ცარიელია თუ არა სია
        if not self.books:
            print("No books found.")
            return

        # გადავუყვებით წიგნების სიას
        for book in self.books:
            print(book.display_info())

    # სათაურის მიხედვით წიგნის მოძიების მეთოდი
    def search_book(self, title: str) -> None:

        for book in self.books:

            # სათაურების შედარება პატარა ასოებით
            if book.title.lower() == title.strip().lower():
                print(book.display_info())
                return

        print("Book not found.")


# მთავარი მენიუს ჩვენების ფუნქცია
def show_menu() -> None:

    print("\n" + "=" * 45)
    print("     IT STEP - BOOK MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add a Book")
    print("2. Show All Books")
    print("3. Search Book by Title")
    print("0. Exit")


# პროგრამის მთავარი ფუნქცია
def main() -> None:

    # BookManager კლასის ობიექტის შექმნა
    manager = BookManager()

    # მთავარი მენიუს ციკლი
    while True:

        show_menu()

        # მომხმარებლის არჩევანის მიღება
        choice = input("\nEnter your choice: ").strip()

        # ახალი წიგნის დამატება
        if choice == "1":

            try:

                title = input("Enter book title: ")
                author = input("Enter book author: ")
                year = int(input("Enter publication year: "))

                # წიგნის ტიპის არჩევა
                print("1. Book")
                print("2. EBook")

                book_type = input("Select book type: ").strip()

                if book_type == "1":
                    book = Book(title, author, year)

                elif book_type == "2":
                    book = EBook(title, author, year)

                else:
                    print("Invalid book type.")
                    continue

                # წიგნის დამატება სიაში
                manager.add_book(book)

            # არასწორი მონაცემების დამუშავება
            except ValueError as e:
                print(f"Error: {e}")

        # ყველა წიგნის ჩვენება
        elif choice == "2":
            manager.show_books()

        # წიგნის სათაურით მოძიება
        elif choice == "3":
            title = input("Enter book title: ").strip()

            if not title:
                print("Title cannot be empty.")
            else:
                manager.search_book(title)

        # პროგრამიდან გასვლა
        elif choice == "0":
            print("Thank you for using Book Manager!")
            break

        # არასწორი არჩევანის დამუშავება
        else:
            print("Invalid choice! Please try again.")


# პროგრამის გაშვება
if __name__ == "__main__":
    main()

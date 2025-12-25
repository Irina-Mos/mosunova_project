# class Book:
#     def __init__(self, author, year):
#         self.author = author
#         self.year = year
#
#     def __str__(self):
#         return (f"Автор: {self.author}\n"
#                 f"Год: {self.year}")
#
#     def __repr__(self):
#         return (f"Автор: {self.author}\n"
#                 f"Год: {self.year}\n"
#                 f"{Book.__dict__}")
#
#     def __len__(self):
#         pass



# oruell = Book("Oruell", 1999)

# a = repr(oruell)
# print(a)

# print(oruell)

class Books:
    def __init__(self, books: dict[str, str]):
        self.books = books

    def __len__(self):
        return len(self.books)

    def add_book(self, book_name, author):
        self.books[book_name] = author
        return self.books





orvell = Books(books={
    "oruell_1984": "Oruell",
    "Трое из леса": "Никитин"
})

print(len(orvell))


class Book:
    def __init__(self, book, author):
       self.book = book
       self.author = author
    def __eq__(self, other):
        if isinstance(other, Book):
            return self.book == other.book and self.author == other.author



game_of_thrones = Book(book={"Game of Thrones": "Game of Thrones"}, author="Martin")

other_book = Book(book={"Game of Thrones": "Game of Thrones"}, author="Martin")

print(game_of_thrones == other_book)
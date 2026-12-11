class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __repr__(self):
        return f"Book(title={self.title!r}, author={self.author!r}, pages={self.pages})"

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.author == other.author and self.title == other.title and self.pages == other.pages

b1 = Book("Война и мир", "Толстой", 1200)
b2 = Book("Война и мир", "Толстой", 1200)
b3 = Book("Война и мир", "Толстой", 1000)   # pages другие

print(b1)         # Book(title='Война и мир', author='Толстой', pages=1200)
print(b1 == b2)   # True
print(b1 == b3)   # False
print([b1, b2])   # [Book(...), Book(...)]  — Python использует __repr__
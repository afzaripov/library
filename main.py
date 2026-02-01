from models import Book

book = Book(
    title="1984",
    authors=["Джордж Оруэлл"],
    year=1949,
    genres=["Антиутопия", "Классика"],
    status="finished",
)

print(book.to_dict())

# Import the required classes
from models import Book, Member, Magazine, DVD


# Create one item of each type
book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Python Monthly", 2, 1)
dvd = DVD("Python 101", 3, 120)


# Create two library members
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)


# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())

    bob.borrow(book)  # This should fail because Alice borrowed it

except ValueError as e:
    print("Could not borrow:", e)


# 2. Return the borrowed book and calculate the late fee
try:
    fee = alice.return_item(book, days_late=3)
    print("Alice returned:", book.describe())
    print("Late fee: Rs", fee)

except ValueError as e:
    print("Could not return:", e)


# 3. Try returning an item that Bob never borrowed
try:
    bob.return_item(book, days_late=0)

except ValueError as e:
    print("Could not return:", e)


# 4. Test the member borrowing limit
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())

    bob.borrow(dvd)  # This should fail because Bob's limit is 1

except ValueError as e:
    print("Could not borrow:", e)


# 5. Demonstrate polymorphism
# All item types use the same late_fee() method
items = [book, magazine, dvd]

for item in items:
    print(
        item.describe(),
        "-> late fee for 3 days: Rs",
        item.late_fee(3)
    )


# 6. Display the total number of items created
print("Total items created:", Book.total_items)


# 7. Demonstrate encapsulation
try:
    print(book.__available)

except AttributeError as e:
    print("Cannot access private attribute:", e)


# Access availability through the public method
print("Book availability:", book.is_available())

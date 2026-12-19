
from abc import ABC, abstractmethod


# Abstract parent class for all library items
class LibraryItem(ABC):
    total_items = 0  # Shared class attribute

    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id
        self.__available = True  # Private attribute

        LibraryItem.total_items += 1

    # Check item availability
    def is_available(self):
        return self.__available

    # Mark item as borrowed
    def mark_borrowed(self):
        self.__available = False

    # Mark item as returned
    def mark_returned(self):
        self.__available = True

    @abstractmethod
    def late_fee(self, days_late):
        pass


# Book class
class Book(LibraryItem):
    DAILY_RATE = 2

    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    def late_fee(self, days_late):
        return days_late * self.DAILY_RATE

    def describe(self):
        return f"Book: {self.title} by {self.author} (ID {self.item_id})"


# Magazine class
class Magazine(LibraryItem):
    DAILY_RATE = 1

    def __init__(self, title, item_id, issue_number):
        super().__init__(title, item_id)
        self.issue_number = issue_number

    def late_fee(self, days_late):
        return days_late * self.DAILY_RATE

    def describe(self):
        return f"Magazine: {self.title} (ID {self.item_id}), Issue {self.issue_number}"


# DVD class
class DVD(LibraryItem):
    DAILY_RATE = 5

    def __init__(self, title, item_id, duration_minutes):
        super().__init__(title, item_id)
        self.duration_minutes = duration_minutes

    def late_fee(self, days_late):
        return days_late * self.DAILY_RATE

    def describe(self):
        return f"DVD: {self.title} (ID {self.item_id}), {self.duration_minutes} minutes"


# Member class for borrowing and returning items
class Member:

    def __init__(self, name, member_id, max_items=3):
        self.name = name
        self.member_id = member_id
        self.max_items = max_items
        self.__borrowed = []  # Private list of borrowed items

    # Borrow an item
    def borrow(self, item):

        # Check whether the item is available
        if not item.is_available():
            raise ValueError("Item is already borrowed.")

        # Check whether the member reached the borrowing limit
        if len(self.__borrowed) >= self.max_items:
            raise ValueError("Borrowing limit reached.")

        # Mark the item as borrowed and add it to the list
        item.mark_borrowed()
        self.__borrowed.append(item)

    # Return an item
    def return_item(self, item, days_late=0):

        # Check whether this member borrowed the item
        if item not in self.__borrowed:
            raise ValueError("This item was not borrowed by this member.")

        # Mark the item as returned
        item.mark_returned()

        # Remove the item from the borrowed list
        self.__borrowed.remove(item)

        # Calculate and return the late fee
        return item.late_fee(days_late)

    # Return borrowed item titles without exposing the private list
    def borrowed_titles(self):
        return [item.title for item in self.__borrowed]

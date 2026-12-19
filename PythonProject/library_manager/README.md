# Library Management System

## 1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is an abstract class because it provides common properties and methods for all library items, but it requires each child class to implement its own late_fee() method. If DVD does not implement late_fee(), Python will treat DVD as an abstract class and will raise a TypeError when we try to create its object.

## 2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

When we try to access item.__available from outside the class, Python raises an AttributeError because the attribute is private through name mangling. We use is_available() because it provides controlled access to the item's availability without directly accessing the private attribute.

## 3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items is a class attribute shared by all objects of the LibraryItem subclasses, and it stores the total number of items created. self.title is an instance attribute, meaning each object has its own title.
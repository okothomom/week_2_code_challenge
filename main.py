# Task 1: Sum of integers in a list
print("=== Task 1: Sum of integers ===")
print("Enter integers separated by spaces:")
user_input = input().split()
integers = [int(x) for x in user_input]
total = sum(integers)
print(f"The sum of the integers is: {total}")

# Task 2: Print favorite books from a tuple
print("\n=== Task 2: Favorite Books ===")
favorite_books = ("To Kill a Mockingbird", "1984", "Pride and Prejudice", "The Great Gatsby", "Harry Potter")
print("My favorite books:")
for book in favorite_books:
    print(book)

# Task 3: Store person information in a dictionary
print("\n=== Task 3: Person Information ===")
person = {}
person['name'] = input("Enter your name: ")
person['age'] = int(input("Enter your age: "))
person['favorite_color'] = input("Enter your favorite color: ")
print("Person information:", person)

# Task 4: Common elements in two sets
print("\n=== Task 4: Common Elements in Sets ===")
print("Enter integers for the first set (separated by spaces):")
set1_input = input().split()
set1 = {int(x) for x in set1_input}
print("Enter integers for the second set (separated by spaces):")
set2_input = input().split()
set2 = {int(x) for x in set2_input}
common_elements = set1.intersection(set2)
print(f"Common elements: {common_elements}")

# Task 5: Words with odd number of characters
print("\n=== Task 5: Odd Length Words ===")
words = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
odd_length_words = [word for word in words if len(word) % 2 == 1]
print("Words with odd number of characters:", odd_length_words)

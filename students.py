#students list
students = ['Brenda', 'Dylan', 'Emily', 'Michael', 'Sarah',
'Musa', 'Lisa', 'David','Sophia', 'James', 'Olivia', 'Daniel', 'Emma', 'Julie'
, 'Ryan', 'Mia', 'Anele', 'Ethan', 'Isabella', 'Amanda', 'Jacob']

#making name a variable
name = input("what is your name? ")

#using if,else statment and the index position

if name in students:
    index_position = students.index(name) + 1
    print(name, "is in the list at index position", index_position)
else:
    print(name, "is not in the list")
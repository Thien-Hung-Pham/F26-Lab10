from person import Person
from student import Student

# Explanation on Polymorphism: In this code, polymorphism is demonstrated
# by using the display_info() method. Both the Person and Student classes have
# a display_info() method, but they return different information. 
# When I call print_details() with a Person object, it displays the person's name and age. 
# When I call print_details() with a Student object, it displays the student's ID. 
# This shows how the same method name can behave differently based on the object type.
def print_details(person):
    print(person.display_info())

def main():
    # Create a Person object
    person = Person("Alice", 40)
    print_details(person)

    # Explanation: display_info() is a method of the Person class that 
    # returns a string containing the person's name and age.
    # For example, if the person's name is "Alice" and age is 40,
    # calling display_info() will return "Name: Alice, Age: 40". 

    # Create a Student object
    student = Student("Bob", 20, "S12345")
    print_details(student)

    # Explanation: display_info() is overridden in the
    # Student class to return only the student ID.



if __name__ == "__main__":
    main()
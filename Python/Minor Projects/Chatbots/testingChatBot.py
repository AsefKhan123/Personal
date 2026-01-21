print("Hi! My name is Asef! Welcome to Texas Education Agency! What is your name?")

# Get user's name
name = input("What is your name? ")

# Get user's grade
grade = input(f"That's wonderful, {name}! I'm here to guide you on what STAAR/EOC tests you'll take based on your grade. Now what grade are you in? (Ex. 6, 7) ")
highschool = [9, 10, 11, 12]

# Check what grades take what tests
if grade == 3:
    print("Wonderful! You'll be taking math and ELA.")
elif grade == 4:
    print("Wonderful! You'll be taking math and ELA.")
elif grade == 5:
    print("Wonderful! You'll be taking math, science, social studies, and ELA.")
elif grade == 6:
    print("Wonderful! You'll be taking math and ELA.")
elif grade == 7:
    print("Wonderful! You'll be taking math and ELA.")
elif grade == 8:
    print("Wonderful! You'll be taking math, science, social studies, and ELA.")
elif grade in highschool:
    print("Depending on what classes you chose to take this year, you have to take Algebra I, US History, Biology, English I and English II.")

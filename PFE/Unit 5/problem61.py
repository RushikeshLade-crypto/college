#Write a function greet user that takes a user’s name as a parameter and prints a personalized greeting message
def greet(user):
    return f"hello {user}"
print(greet(user=input("What is your name: ")))
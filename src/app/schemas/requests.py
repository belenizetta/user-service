# Create a new user
new_user = User("Alice Smith", "alice.smith@example.com", "newsecret")
new_user.save()

# Retrieve a user by email
user = User.get_by_email("alice.smith@example.com")
print(user.name, user.email)

# Update the user
user.name = "Alice Updated"
user.save()
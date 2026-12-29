from app.security.password import (
    hash_password,
    verify_password
)


password = "TestingPassword123!"

hashed = hash_password(password)

print("Password hashing successful")

result = verify_password(
    password,
    hashed
)

print("Password verification:", result)

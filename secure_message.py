import hashlib
from cryptography.fernet import Fernet

# Generate a key (normally save and reuse it)
key = Fernet.generate_key()
cipher = Fernet(key)

# Accept user input
message = input("Enter a message: ")

# Create SHA-256 hash
original_hash = hashlib.sha256(message.encode()).hexdigest()

# Encrypt the message
encrypted_message = cipher.encrypt(message.encode())

# Decrypt the message
decrypted_message = cipher.decrypt(encrypted_message).decode()

# Hash the decrypted message
decrypted_hash = hashlib.sha256(decrypted_message.encode()).hexdigest()

# Verify integrity
integrity_verified = original_hash == decrypted_hash

# Display results
print("\n--- Results ---")
print(f"Original Message: {message}")
print(f"SHA-256 Hash: {original_hash}")
print(f"Encrypted Message: {encrypted_message}")
print(f"Decrypted Message: {decrypted_message}")
print(f"Integrity Verified: {integrity_verified}")
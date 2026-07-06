This project shows the use of cryptographic methods to protect data. THe app accepts a message from the user, generates a SHA-256 hash to establish integrity, encrypts it using symmetric ecryption, decrypts it, and verifies that the message was not altered via comparing hashes. 

HOW THE PROGRAM WORKS
1. User enters their message
2. The program generates a SHA-256 hash of the message
3. THe message is encrypted via symmetric encryption
4. THe encrypted message is then decrypted
5. A new SHA-256 hash is generated from the decrytped message
THe original and decrypted hashes are then compared to verify their integrity

CONFIDENTIALITY 
Confidentiality is maintained through symmetric encryption. The message is encrypted before storage/transmission, preventing users without authorization from reading it. ONly users with the right encryption key can decrypt the data.

AVAILABILITY
Availability is supported because users with authorization can decrypt the data and access it whenever the key is available. THe system is reliable, allowing access to protected data.

ENTROPY AND KEY GENERATION
High Entropy produces unpredictable keys, making it harder for attacks to succeed. In this project, the encryption key is generated using a secure random proccess via the cryptography library. Strong key generation is essential because the security of the symmetric encryption depends on the unpredictability of the key.

TECHNOLOGIES USED
1. Python 3
2. hashlib (SHA-256)
3. cryptography (Fernet/AES-based encryption)
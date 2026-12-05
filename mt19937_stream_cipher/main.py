import random
import string
import time

# ==========================================
# PART A: MT19937 Stream Cipher & Seed Recovery
# ==========================================

def mt19937_xor_cipher(data: bytes, seed: int) -> bytes:
    """Encrypts or decrypts bytes using MT19937 8-bit keystream outputs."""
    rng = random.Random(seed)  # Python's random uses MT19937
    keystream = bytes([rng.getrandbits(8) for _ in range(len(data))])
    return bytes([b ^ k for b, k in zip(data, keystream)])

print("--- PART A: STREAM CIPHER TEST ---")
# 1 & 2. Verify encryption and decryption
test_msg = b"Hello Cryptography Lab!"
test_seed = 12345
encrypted_test = mt19937_xor_cipher(test_msg, test_seed)
decrypted_test = mt19937_xor_cipher(encrypted_test, test_seed)

print(f"Original : {test_msg.decode()}")
print(f"Encrypted: {encrypted_test.hex()}")
print(f"Decrypted: {decrypted_test.decode()}")
assert test_msg == decrypted_test, "Verification failed!"

print("\n--- PART A: 16-BIT SEED BRUTE FORCE ---")
# 3. Generate random prefix (5-20 chars) + 14 'A's, encrypt with 16-bit seed
prefix_len = random.SystemRandom().randint(5, 20)
prefix = ''.join(random.SystemRandom().choice(string.printable.strip()) for _ in range(prefix_len))
known_crib = "A" * 14
plaintext = (prefix + known_crib).encode('utf-8')

secret_seed = random.SystemRandom().randint(0, 65535)  # 16-bit seed (0 to 2^16 - 1)
ciphertext = mt19937_xor_cipher(plaintext, secret_seed)

print(f"Target Plaintext (hidden from attacker): {plaintext.decode()}")
print(f"Ciphertext (hex): {ciphertext.hex()}")

# 4. Brute-force all 65,536 seeds
recovered_seed = None
recovered_plaintext = None

for candidate_seed in range(65536):
    candidate_pt = mt19937_xor_cipher(ciphertext, candidate_seed)
    if known_crib.encode('utf-8') in candidate_pt:
        recovered_seed = candidate_seed
        recovered_plaintext = candidate_pt
        break

# 5. Verify result
print(f"Recovered Seed  : {recovered_seed} (Actual: {secret_seed})")
print(f"Recovered Text  : {recovered_plaintext.decode()}")
assert recovered_seed == secret_seed and recovered_plaintext == plaintext
print("Verification    : SUCCESS (Full plaintext & 14 'A's confirmed)\n")


# ==========================================
# PART B: Predictable Password Reset Tokens
# ==========================================

def generate_reset_token(unix_seed: int) -> str:
    """Generates a 16-byte token in hex using MT19937 seeded with unix_seed."""
    rng = random.Random(unix_seed)
    token_bytes = bytes([rng.getrandbits(8) for _ in range(16)])
    return token_bytes.hex()

print("--- PART B: PREDICTABLE RESET TOKEN ATTACK ---")
# 6, 7, 8. Generate token using current Unix timestamp
actual_T = int(time.time())
observed_token = generate_reset_token(actual_T)
print(f"Generated at Unix Timestamp (T): {actual_T}")
print(f"Observed Reset Token (Hex)     : {observed_token}")

# 9, 10. Attacker searches interval [T_approx - 300, T_approx + 300]
# (Simulating attacker knowing approximate time within +/- 5 minutes)
attacker_approx_T = actual_T + random.SystemRandom().randint(-120, 120)
start_window = attacker_approx_T - 300
end_window = attacker_approx_T + 300

tested_count = 0
recovered_T = None

for candidate_T in range(start_window, end_window + 1):
    tested_count += 1
    if generate_reset_token(candidate_T) == observed_token:
        recovered_T = candidate_T
        break

# 11. Report and verify
print(f"Search Interval    : [{start_window}, {end_window}]")
print(f"Timestamps Tested  : {tested_count}")
print(f"Recovered Timestamp: {recovered_T} (Actual: {actual_T})")

verified_token = generate_reset_token(recovered_T)
print(f"Regenerated Token  : {verified_token}")
assert verified_token == observed_token
print("Verification       : SUCCESS (Token matches exactly)")
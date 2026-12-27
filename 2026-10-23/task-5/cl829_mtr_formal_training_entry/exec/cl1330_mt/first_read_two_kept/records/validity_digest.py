"""The digest that `validity` in Wayformer's qualification.json has if all 30 future frames of all 5,867 windows are valid: SHA-256 over 5,867 x 30 true bytes."""
import hashlib
print('5867 x 30 true bytes', hashlib.sha256(b'\x01' * (5867 * 30)).hexdigest())

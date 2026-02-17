# Step 2 - Strengthening Through Variations
my attempt

```py 
def check_palindrome(text_to_check): 
# Step 1: Normalize the text (remove spaces/punctuation and lowercase it) # We do this first so we aren't comparing 'A' to 'a' or skipping spaces manually character = [] for char in text_to_check: if char.isalnum(): character.append(char.lower())

# Step 2: Set up our pointers
left = 0
right = len(character) - 1

# Step 3: Loop until the pointers meet in the middle
while left < right:
    if character[left] != character[right]:
        print("Not a palindrome")
        print(character.index(character[left]))
        return False
    
    # Move pointers closer together
    left += 1
    right -= 1
    
print("Is a palindrome")
return True

```

# AI Generated 

```py
import re  # Used for pattern-based string cleaning

def check_palindrome(s: str) -> bool:
    # Guard clause: handle None input explicitly
    # Prevents calling methods on a NoneType
    if s is None:
        print("not palindrome")
        return False

    # Remove all non-alphanumeric characters (letters and digits)
    # casefold() makes the comparison case-insensitive
    cleaned = re.sub(r'[^a-z0-9]', '', s.casefold())

    # Initialize two pointers at the start and end of the cleaned string
    left, right = 0, len(cleaned) - 1

    # Compare characters moving inward from both ends
    while left < right:
        # If a mismatch is found, it's not a palindrome
        if cleaned[left] != cleaned[right]:
            print("not palindrome")
            return False
        # Move the pointers toward the center
        left += 1
        right -= 1

    # If all mirrored characters match, it's a palindrome
    print("is palindrome")
    return True
```


# Reflect on what AI added that you didn't consider initially.

it made the code more efficient and arranged and showed me they are more better and optimized way to write the code
at first i missed the edge case for puctuation and empty string and none but AI helped with that.
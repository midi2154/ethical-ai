*** Step 2 - Strengthening Through Variations ***

***my attempt ***

```PY 
def check_palindrome(text_to_check):
    # Step 1: Normalize the text (remove spaces/punctuation and lowercase it)
    # We do this first so we aren't comparing 'A' to 'a' or skipping spaces manually
    character = []
    for char in text_to_check:
        if char.isalnum():
            character.append(char.lower())
    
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

#Testing the phrase
check_palindrome('A man a plan a canal Panama')

``` 

***AI generated solutions ***

``` py
import re  # Import regular expressions module for pattern-based string cleaning

# AI was used after writing this solution to verify time complexity,
# edge cases (Unicode, empty strings), and confirm understanding of the two-pointer approach.

def check_palindrome(s: str) -> bool:
    cleaned = re.sub(r'[^a-z0-9]', '', s.casefold())  # Convert to lowercase and remove non-alphanumeric characters
    
    left, right = 0, len(cleaned) - 1  # Initialize two pointers at start and end of string

    while left < right:  # Continue checking until pointers meet
        if cleaned[left] != cleaned[right]:  # Compare characters at both ends
            return False  # Return False if mismatch is found
        left += 1  # Move left pointer forward
        right -= 1  # Move right pointer backward

    return True  # Return True if no mismatches were found

```
In this implementation, I used the two-pointer technique to check whether the string is a palindrome. After cleaning the string (removing non-alphanumeric characters and converting to lowercase), I placed one pointer at the beginning of the string and another at the end. The idea is to compare characters moving inward from both sides.

What I understood from this approach is that it saves time  because it only requires a single pass through half of the string, making the time complexity O(n) and space complexity O(1).






*** Reflect on what AI added that you didn't consider initially. ***

It made the code more efficient and arranged and showed me they are more better and optimized way to write the code
at first i missed the edge case for puctuation and empty string and none but AI helped with that.
The AI was able to generate a more efficient code , the new code is ways more optimized uses less computed time and memory compared to my codee , it also handled more edge cases like empty strings , numbers , special characters and empty spaces. It showed me there is always a better way to improve my code and i only needed to do more research.
# Step 2 - Strengthening Through Variations
my attempt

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

# OR
def is_palindrome_advanced(text):
    cleaned_text = ""

    # Remove spaces and punctuation, keep only letters and numbers
    for char in text:
        if char.isalnum():
            cleaned_text += char.lower()

    left = 0
    right = len(cleaned_text) - 1

    while left < right:
        if cleaned_text[left] != cleaned_text[right]:
            print('is  not palindrome')
            return False, left
        left += 1
        right -= 1
    
    print('is palindrome')
    return True, None



is_palindrome_advanced('A man a plan a canal Panama')


def is_palindrome_advanced(text):
    # Create an empty string that will store a "cleaned" version of the text
    # (only letters and numbers, no spaces or punctuation)
    cleaned_text = ""

    # Go through each character in the original text
    for char in text:
        # Check if the character is a letter or a number
        # (this ignores spaces, commas, symbols, etc.)
        if char.isalnum():
            # Convert the character to lowercase and add it to cleaned_text
            # This makes the check case-insensitive (A == a)
            cleaned_text += char.lower()

    # Set two pointers:
    # 'left' starts at the beginning of the cleaned text
    # 'right' starts at the end of the cleaned text
    left = 0
    right = len(cleaned_text) - 1

    # Keep checking characters from both ends moving toward the center
    while left < right:
        # If characters at the current positions don’t match,
        # it’s not a palindrome
        if cleaned_text[left] != cleaned_text[right]:
            print('is not palindrome')
            # Return False and the position where mismatch happened
            return False, left

        # Move the left pointer one step forward
        left += 1
        # Move the right pointer one step backward
        right -= 1

    # If the loop finishes without finding mismatches,
    # the text is a palindrome
    print('is palindrome')
    return True, None


# Example usage:
# This should print "is palindrome"
# because when cleaned, it becomes:
# "amanaplanacanalpanama"
is_palindrome_advanced('A man a plan a canal Panama')





#Testing the phrase check_palindrome('A man a plan a cana Panama')



# Reflect on what AI added that you didn't consider initially.

it made the code more efficient and arranged
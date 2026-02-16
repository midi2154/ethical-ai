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




#Testing the phrase check_palindrome('A man a plan a cana Panama')



# Reflect on what AI added that you didn't consider initially.

it made the code more efficient and arranged
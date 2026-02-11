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

#Testing the phrase check_palindrome('A man a plan a cana Panama')

# Reflect on what AI added that you didn't consider initially.

it made the code more efficient and arranged
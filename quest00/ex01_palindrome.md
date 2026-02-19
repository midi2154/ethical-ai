# step 1 - do it yoourself

## Write pseudocode for a function that checks if a string is a palindrome.


# Psuedocode
Take the  string
Convert it to lowercase so letter case does not affect the string comparisons
Remove spaces so words can be compared fairly
Reverse the cleaned string
Compare the cleaned string with its reversed version
If both are the same, the string is a palindrome
and if not, it is not a palindrome

# OR

INPUT original_string

SET cleaned_string TO lowercase version of original_string

REMOVE all spaces from cleaned_string

SET reversed_string TO reverse of cleaned_string

IF cleaned_string is equal to reversed_string THEN
    OUTPUT "The string is a palindrome"
ELSE
    OUTPUT "The string is not a palindrome"
END IF

END


#code
#The Palindrome Challenge 

```py 
def check_palindrome(text_to_check):
    # Store the original input
    original_text = text_to_check

    # Reverse the string using slicing
    reversed_text = text_to_check[::-1]

    # Compare original and reversed strings
    if original_text == reversed_text:
        print('is palindrome')
        return True  # Return True if they match
    else:
        print('not palindrome')
        return False  # Return False if they do not match


# Function calls (test cases)
check_palindrome('A man a plan a canal panama')
check_palindrome('racecar')
check_palindrome('hello')



```



Testing

I tested the word "racecar" and the function returned True.

I tested the word "hello" and the function returned False.

I tested the sentence "A man a plan a canal Panama" and it returned False because spaces and capital letters are not handled yet inthis code.

***STEP 2 ***
# use AI to learn

def check_palindrome(text_to_check):
    # 1. Clean the text: keep only letters/numbers and make lowercase
    cleaned = "".join(char.lower() for char in text_to_check if char.isalnum())
    
    # 2. Compare using slicing (fastest in Python)
    return cleaned == cleaned[::-1]

#This will now return True
print(check_palindrome('A man a plan a canal Panama'))


***Step 3 - Reflection ***
What did you learn from solving it before asking AI?

i learnt they are cleaner and more efficient ways to write the code , also they are some edge cases my original implementation didnt cover
How is your understanding different now?
The time complexity of this solution is O(n).

Edge cases to consider include empty strings, single characters, and strings with spaces or punctuation.

I learned that empty strings and single characters should also be considered.

I learned there are other approaches such as comparing characters from both ends.

***How is your understanding different now?***

it did improve , i made a mistake in my orginal code and the AI was able to pinpoint where the mistake was

***Could you now write similar functions (e.g., reverse a string) without help?***

Yes, im confident i can write something similar without the help of AI



# step 1 - do it yoourself

## Write pseudocode for a function that checks if a string is a palindrome.


# Psuedocode
Take the input string
Convert it to lowercase so letter case does not affect the string comparisons
Remove spaces so words can be compared fairly
Reverse the cleaned string
Compare the cleaned string with its reversed version
If both are the same, the string is a palindrome
and if not, it is not a palindrome

# code
#The Palindrome Challenge 
def check_palindrome(text_to_check):

    store original text
    original_text= text_to_check

    reverse string 
    reversed_text=text_to_check[:: -1]

    #compare original text with reversed
    #return true or false 
    if original_text == reversed_text:
        print ('is palindrome')

        return true
    else:
        print('not palindrome')
        return false


# function call
check_palindrome('A man a plan a canal panama')
check_palindrome('racecar')
check_palindrome('hello')

Testing

I tested the word "racecar" and the function returned True.

I tested the word "hello" and the function returned False.

I tested the sentence "A man a plan a canal Panama" and it returned False because spaces and capital letters are not handled yet inthis code.

# use AI to learn

The time complexity of this solution is O(n).

Edge cases to consider include empty strings, single characters, and strings with spaces or punctuation.

A better approach is the two-pointer method, which uses O(1) extra space and can stop early if there’s a mismatch.


What I Learned After Using AI

I learned that the time complexity of this solution is O(n).

I learned that empty strings and single characters should also be considered.

I learned there are other approaches such as comparing characters from both ends.



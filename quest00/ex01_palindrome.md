# step 1 - do it yoourself

## Write pseudocode for a function that checks if a string is a palindrome.



Take the input string
Convert it to lowercase so letter case does not affect the string comparisons
Remove spaces so words can be compared fairly
Reverse the cleaned string
Compare the cleaned string with its reversed version
If both are the same, the string is a palindrome
and if not, it is not a palindrome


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

#function call
check_palindrome('A man a plan a canal panama')




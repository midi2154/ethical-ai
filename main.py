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
is_palindrome_advanced('racecar')
is_palindrome_advanced('hello me')

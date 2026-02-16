def na_pali(text):
    text = text.lower()
    reversed_text = text[::-1]
    if text == reversed_text:
        print('is palindrome')
        return True
    else :
        print('not palindrome')
        return False

na_pali('racecar')
na_pali('hello world')
na_pali('A man a plan a cana Panama')
na_pali('A man a plan a canal Panama')
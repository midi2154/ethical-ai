import re

def check_palindrome(s: str) -> bool:
    if s is None:
        print("not palindrome")
        return False

    cleaned = re.sub(r'[^a-z0-9]', '', s.casefold())
    left, right = 0, len(cleaned) - 1

    while left < right:
        if cleaned[left] != cleaned[right]:
            print("not palindrome")
            return False
        left += 1
        right -= 1

    print("is palindrome")
    return True



check_palindrome("racecar")
check_palindrome("121")
check_palindrome("#mum#")
check_palindrome(None)
check_palindrome("")
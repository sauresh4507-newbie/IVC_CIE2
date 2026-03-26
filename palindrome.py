def check_palindrome(text):
    cleaned_text = str(text).replace(" ", "").lower()
    
    if cleaned_text == cleaned_text[::-1]:
        print(f"'{text}' is a Palindrome!")
        return True
    else:
        print(f"'{text}' is NOT a Palindrome.")
        return False


check_palindrome("radar")
check_palindrome("Racecar")
check_palindrome("hello")
check_palindrome(12321)
check_palindrome("nurses run")

from collections import deque
import re


def is_palindrome(text: str):
    cleaned_text = re.sub(r'[\W\s]', '', text)
    dq = deque(cleaned_text.lower())

    while len(dq) > 1:
        first = dq.popleft()
        second = dq.pop()
        if first != second:
            return False

    return True


print(is_palindrome("hello"))
print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("level"))
print(is_palindrome("opaapo"))

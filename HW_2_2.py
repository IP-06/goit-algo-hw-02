from collections import deque

def is_palindrome(text) -> bool:
    clear = ''.join(text.lower().split())
    char_deque = deque(clear)

    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False
    return True

print(is_palindrome("Python"))
print(is_palindrome("OpenAI"))
print(is_palindrome("Was it a car or a cat I saw"))
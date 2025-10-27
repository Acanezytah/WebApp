class Palindrome:

    def __init__(self, phrase):
        self.phrase = phrase

    def is_palindrome(self) -> bool:
        # Logica de programacion para determinar si es palindromo o no 
        cleaned_phrase = ''.join(char.lower() for char in self.phrase if char.isalnum())
        if cleaned_phrase == cleaned_phrase[::-1]:
            return True
        return False
    

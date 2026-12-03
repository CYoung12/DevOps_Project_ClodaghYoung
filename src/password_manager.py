
class PasswordManager:
    ##Manages password checking, generation and security.

    def __init__(self):
        self.min_length = 12

    def check_length(self, password):
        ##Check if a password meets the minimum length.
        return len(password) >= self.min_length

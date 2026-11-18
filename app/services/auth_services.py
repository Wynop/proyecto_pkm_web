


class AuthService:
    
    def __init__(self):
        self = self
        
    def valid_trainer(self, name):
        if len(name) < 3 or len(name) > 15:
            return ("The name must be between 3 and 15 characters long.", False)
        else:
            return (name, True)
        
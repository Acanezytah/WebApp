import random
class Randomizer:

    random_ultra_number = random.randint(1, 100)

    def __init__(self, numberOne, numberTwo, numberThree):
        self.numberOne = numberOne
        self.numberTwo = numberTwo
        self.numberThree = numberThree
        

    def is_the_same(self) -> bool:      
        # Logica de programacion para determinar si uno de los numeros coincide con el random
        if (self.numberOne == self.random_ultra_number or
            self.numberTwo == self.random_ultra_number or
            self.numberThree == self.random_ultra_number):
            return True
        return False

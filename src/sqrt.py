from functools import lru_cache
from fractions import Fraction as Ratio
from specials import Special
from intervals import Interval



@lru_cache(10000)
def get_perfect_square(x: int):
    result = Interval(Ratio(0), Ratio(1))

    while result.high * result.high < x:
        result.low = result.high
        result.high *= 2
    
    if result.high * result.high == x:
        return result.high
    
    while True:
        halfway = (result.low + result.high) // 2
        if halfway * halfway == x:
            return halfway
        elif halfway == result.low:
            return result
        elif halfway * halfway < x:
            result.low = halfway
        else:
            result.high = halfway

class sqrt:
    DOMAIN = Interval(0, Special("+INF"))
    RANGE = Interval(0, Special("+INF"))

    def __init__(self, x):
        """
        The square root function, but as an object.

        Parameters:
            x = The input of the square root function
        
        Attributes:
            sqrt.DOMAIN = [0,+Inf] - The Interval of valid x values
            sqrt.RANGE = [0,+Inf] - The Interval of valid sqrt(x) values
            
            self.x = The input of the square root function
            self.y = The output of the square root function, an Interval until if/when the exact value is identified
            self.guess_low = Whether the low side of self.y was most recently written to
            self.is_prepared = Whether self.prepare() was called.  If not, then self.y == sqrt.RANGE
        """

        if not x in sqrt.DOMAIN:
            raise ValueError(f"x must be within the Interval {sqrt.DOMAIN}")
        
        if type(x) == Special and x.value == "+INF":
            self.x = x
            self.y = x
            
            self.guess_low = False
            self.is_prepared = True

            return None
        
        self.x = x
        self.y = sqrt.RANGE

        self.guess_low = False
        self.is_prepared = False
    
    def prepare(self):
        """
        Initial calculations to better fit the self.x value
        """

        self.y = Interval(Ratio(0), Ratio(1))

        match self.x:
            case int():
                self.y = get_perfect_square(self.x)
            case Ratio():
                a_root = get_perfect_square(self.x.numerator)
                b_root = get_perfect_square(self.x.denominator)

                if (type(a_root) is int) and (type(b_root) is int):
                    self.y = Ratio(a_root, b_root)
                else:
                    self.y = a_root / b_root
            case Special():
                if self.x.value == "+INF":
                    self.y = Special("+INF")
            case _:
                while self.y.high * self.y.high < self.x:
                    self.y.low = self.y.high
                    self.y.high *= 2
        
        self.is_prepared = True
    
    def step(self):
        """
        Performs a single step of optimizing the self.y Interval using Newton's Method
        """

        if not type(self.y) is Interval:
            raise TypeError("self.step() should only be called when self.y is of type Interval")
        
        if self.guess_low:
            guess = self.y.low
        else:
            guess = self.y.high
        
        guess -= (guess * guess - self.x) / (2 * self.x)

        if type(self.x) in [int, Ratio]:
            if guess * guess == self.x:
                self.y = guess

        if guess * guess < self.x:
            self.y.low = guess
            self.guess_low = True
        elif guess * guess > self.x:
            self.y.high = guess
            self.guess_low = False
        elif type(self.x) is Interval:
            raise NotImplemented("self.x is an Interval which doesn't allow sufficient improvement of self.y for the relevant query (I have not determined how to best resolve this)")
    
    # ==============
    # String Methods
    # ==============

    # str(self)
    # print(self)
    def __str__(self):
        pass

    # repr(self)
    def __repr__(self):
        return self.__str__()
    
    # ==================
    # Comparison Methods
    # ==================

    # self == other
    def __eq__(self, other):

        # Directly compare inputs
        if type(other) == sqrt:
            return self.x == other.x
        
        # Directly compare outputs
        if type(self.y) in [int, Ratio]:
            if hasattr(other, "y"):
                if type(other.y) in [int, Ratio]:
                    return self.y == other.y
        
        # Compare input with other squared
        if other >= 0:
            return self.x == other ** 2
        return False



if __name__ == "__main__":

    x = Ratio(1, 2)

    for n in range(10):
        print(n, get_perfect_square(n))
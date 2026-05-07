from fractions import Fraction as Ratio
from specials import Special



class Interval:
    def __init__(self, low, high, includes_low: bool = True, includes_high: bool = True):
        """
        A continuous window of numbers defined by the endpoints which individually may be included or not.

        Parameters:
            low = The low endpoint of the Interval
            high = The high endpoint of the Interval
            includes_low: bool = Whether low is part of the Interval or just outside it
            includes_high: bool = Whether high is part of the Interval or just outside it
        
        Notes:

        """

        if low > high:
            raise ValueError("Interval.low must not be greater than Interval.high")
        
        if low == high:
            if not(includes_low and includes_high):
                raise ValueError("When Interval.low == Interval.high, both Interval.includes_low and Interval.includes_high must be True")
        
        self.low = low
        self.high = high

        self.includes_low = includes_low
        self.includes_high = includes_high
    
    # =================
    # String Operations
    # =================

    # str(self)
    def __str__(self):
        left_bracket = "[" if self.includes_low else "("
        right_bracket = "]" if self.includes_high else ")"
        return f"{left_bracket}{self.low},{self.high}{right_bracket}"
    
    # repr(self)
    def __repr__(self):
        return self.__str__()
    
    # =====================
    # Comparison Operations
    # =====================

    def __contains__(self, other):
        match other:
            case Interval():
                pass
            case int() | Ratio():
                pass
            case Special():
                pass

    # self == other
    def __eq__(self, other):
        pass

    # =====================
    # Arithmetic Operations
    # =====================

    # abs(self)
    def __abs__(self):
        if self.low >= 0:
            return self
        elif self.high == 0:
            return 
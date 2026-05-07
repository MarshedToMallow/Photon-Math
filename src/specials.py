from fractions import Fraction as Ratio



class Special:
    def __init__(self, value: str):
        """
        A class for handling special values.

        Parameters:
            value: str = The string representation of the value (i.e. "+INF", "-INF", or "NAN")

        Notes:
            Currently, NaN will always raise a ValueError.  This is subject to change depending on how it impacts the project(s) I implement it in.
        """

        if not value in ["+INF", "-INF", "NAN"]:
            raise ValueError("Special only accepts value as \"+INF\", \"-INF\", or \"NAN\", though currently \"NAN\" raises another error.")
        
        if value == "NAN":
            raise ValueError("Special value of \"NAN\" currently always raises an error, since it is generally the result of indetermine arithmetic.")
        
        self.value = value
    
    # ==============
    # String Methods
    # ==============

    # str(self)
    # print(self)
    def __str__(self):
        match self.value:
            case "+INF":return "+∞"
            case "-INF":return "-∞"
            case "NAN":return "NaN"
    
    # repr(self)
    def __repr__(self):
        return self.__str__()
    
    # ==================
    # Comparison Methods
    # ==================

    # self == other
    def __eq__(self, other):
        if self.value == "NAN":return False
        match other:
            case Special():
                if other.value == "NAN":return False
                return self.value == other.value
            case int() | Ratio():
                return False
    
    # self != other
    def __ne__(self, other):
        if self.value == "NAN":return False
        match other:
            case Special():
                if other.value == "NAN":return False
                return self.value != other.value
            case int() | Ratio():
                return True
    
    # self < other
    def __lt__(self, other):
        if self.value == "NAN":return False
        match other:
            case Special():
                if other.value == "NAN":return False
                return self.value == "-INF" and other.value == "+INF"
            case int() | Ratio():
                return self.value == "-INF"
    
    # self <= other
    def __le__(self, other):
        if self.value == "NAN":return False
        match other:
            case Special():
                if other.value == "NAN":return False
                return self.value == "-INF" or other.value == "+INF"
            case int() | Ratio():
                return self.value == "-INF"
    
    # self > other
    def __gt__(self, other):
        if self.value == "NAN":return False
        match other:
            case Special():
                if other.value == "NAN":return False
                return self.value == "+INF" and other.value == "-INF"
            case int() | Ratio():
                return self.value == "+INF"

    # self >= other
    def __ge__(self, other):
        if self.value == "NAN":return False
        match other:
            case Special():
                if other.value == "NAN":return False
                return self.value == "+INF" or other.value == "-INF"
            case int() | Ratio():
                return self.value == "+INF"
    
    # ==================
    # Arithmetic Methods
    # ==================

    # abs(self)
    def __abs__(self):
        match self.value:
            case "+INF":return Special("-INF")
            case "-INF":return Special("+INF")
            case "NAN":return Special("NAN")
    
    # -self
    def __neg__(self):
        match self.value:
            case "+INF":return Special("-INF")
            case "-INF":return Special("+INF")
            case "NAN":return Special("NAN")
    
    # self + other
    def __add__(self, other):
        if self.value == "NAN":return Special("NAN")
        match other:
            case Special():
                if self.value == other.value:return Special(self.value)
                return Special("NAN")
            case int() | Ratio():
                return Special(self.value)
    
    # other + self
    def __radd__(self, other):
        return self.__add__(other)
    
    # self - other
    def __sub__(self, other):
        return self.__add__(-other)
    
    # other - self
    def __rsub__(self, other):
        return (-self).__add__(other)
    
    # self * other
    def __mul__(self, other):
        if self.value == "NAN":return Special("NAN")
        match other:
            case Special():
                if other.value == "NAN":return Special("NAN")
                elif self.value == other.value:return Special("+INF")
                return Special("-INF")
            case int() | Ratio():
                if other == 0:return Special("NAN")
                elif other > 0:return Special(self.value)
                return -self
    
    # other * self
    def __rmul__(self, other):
        return self.__mul__(other)
    
    # self / other
    def __truediv__(self, other):
        if self.value == "NAN":return Special("NAN")
        match other:
            case Special():
                return Special("NAN")
            case int() | Ratio():
                if other > 0:
                    return Special(self.value)
                elif other < 0:
                    return -self
                raise ZeroDivisionError("Not even Special can be divided by 0")
    
    # other / self
    def __rtruediv__(self, other):
        if self.value == "NAN":return Special("NAN")
        match other:
            case Special():
                return Special("NAN")
            case int() | Ratio():
                return 0
    
    # self // other
    def __floordiv__(self, other):
        if self.value == "NAN":return Special("NAN")
        match other:
            case Special():
                return Special("NAN")
            case int() | Ratio():
                if other > 0:
                    return Special(self.value)
                elif other < 0:
                    return -self
                raise ZeroDivisionError("Not even Special can be divided by 0")
    
    # other // self
    def __rfloordiv__(self, other):
        if self.value == "NAN":return Special("NAN")
        match other:
            case Special():
                return Special("NAN")
            case int() | Ratio():
                return 0
    
    # self % other
    def __mod__(self, other):
        if self.value == "NAN":return Special("NAN")
        match other:
            case Special():
                return Special("NAN")
            case int() | Ratio():
                raise NotImplemented("Modulo is not yet implemented for Special and int or Ratio")
    
    # other % self
    def __mod__(self, other):
        if self.value == "NAN":return Special("NAN")
        match other:
            case Special():
                return Special("NAN")
            case int() | Ratio():
                raise NotImplemented("Modulo is not yet implemented for Special and int or Ratio")



if __name__ == "__main__":
    
    inf = Special("+INF")
    ninf = Special("-INF")

    assert 1 / inf == 0, "hmm"
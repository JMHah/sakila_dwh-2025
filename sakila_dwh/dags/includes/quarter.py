import datetime

class Quarter():
    """
    class that calculates quarter related information for a given date

    Quarter.number # contains the quarter number (1-4)
    Quarter.name # contains the quarter name (Q1-Q4)
    Quarter.year_quarter # contains the year and qrt as string
    """
    def __init__(self, dt: datetime):
        """
        contructor calculates the number and name of the quarter for the given date
        param dt: datetime object
        """
        month = dt.month
        if month <= 3:
            self.number = 1
        elif month <=6:
            self.number = 2
        elif month <=9:
            self.number = 3
        else:
            self.number = 4

        self.name = f"Q{self.number}"
        self.year_quarter = f"{dt.year}-Q{self.number}"
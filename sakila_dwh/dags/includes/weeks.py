import calendar
import datetime

class Weeks():
    """
    class that calclulates week related information for a given date
    """
    def get_week_of_year(self, dt: datetime):
        """
        returns the index of the week of the year that given date falls into
        param dt: datetime object
        return: int
        """
        calendar.setfirstweekday(6) # set Sunday as the first day of the week

        week_num_of_year = int(dt.strftime("%U"))  # week number of year starting with Sunday as the first day of the week

        cal = calendar.monthcalendar(dt.year, 1) 
        if cal[0][0] == 0:
            adjustment = 1
        else:
            adjustment = 0
        return week_num_of_year + adjustment
    
    def get_week_of_month(self, dt):
        """
        returns the index of the week of the month that given date falls into
        param dt: datetime object
        return: int
        """
        calendar.setfirstweekday(6) # set Sunday as the first day of the week

        cal = calendar.monthcalendar(dt.year, dt.month)

        days_in_week = [dt.day in wk for wk in cal] # list of boolean values indicating if the day is in that week

        return days_in_week.index(True) + 1  # adding 1 to convert from 0-based index to 1-based week number
    


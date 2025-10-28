import datetime
import calendar
from includes.quarter import Quarter
from includes.weeks import Weeks

def generate_dim_date():
    """
    Function which generates all the rows for the date dimension

    :returns dict: containing 'columns' and 'values' keys for the date dimension
    """
    start_date = datetime.datetime(year = 1980, month = 1, day = 1)
    end_date = datetime.datetime(year = 2008, month = 1, day = 1)
    d = datetime.timedelta(days=1)

    date_rows = []

    cdate = start_date
    date_key = 1
    while cdate < end_date:
        month_of_year_num = cdate.strftime("%m").replace("0","")
        day_of_month_num = cdate.strftime("%d").replace("0","")

        year = cdate.strftime("%Y")
        quarter = Quarter(cdate)
        weeks_obj = Weeks()
        month_range = calendar.monthrange(int(year), int(month_of_year_num))
        last_day_of_month = month_range[1]

        # Create our row as a dictionary of field names and values
        # this improves the readability of the code GREATLY when there are this many rows
        row = {
            'date_key': date_key,
            'date_value': cdate,  # this is the datetime object, Python can bulk_copy this into a MSSQL DATE column
            'date_short': f"{month_of_year_num}/{day_of_month_num}/{year}",  # 1/1/1980
            'date_medium': f"{calendar.month_abbr[cdate.month]} {day_of_month_num}, {year}",  # Jan 1, 1980
            'date_long': f"{calendar.month_name[cdate.month]} {day_of_month_num}, {year}",  # January 1, 1980
            'date_full': f"{calendar.day_name[cdate.weekday()]}, {calendar.month_name[cdate.month]} {day_of_month_num}, {year}",  # Friday, January 1, 1980
            'day_in_year': int(cdate.strftime('%j')),
            'day_in_month': int(day_of_month_num),
            'is_first_day_in_month': "Yes" if int(day_of_month_num) == 1 else "No",
            'is_last_day_in_month': "Yes" if int(day_of_month_num) == last_day_of_month else "No",
            'day_abbreviation': calendar.day_abbr[cdate.weekday()],  # Fri
            'day_name': calendar.day_name[cdate.weekday()],  # Friday
            'week_in_year': weeks_obj.get_week_of_year(cdate),
            'week_in_month': weeks_obj.get_week_of_month(cdate),
            'is_first_Day_in_week': "Yes" if calendar.day_abbr[cdate.weekday()] == "Sun" else "No",
            'is_last_Day_in_week': "Yes" if calendar.day_abbr[cdate.weekday()] == "Sat" else "No",
            'month_number': int(month_of_year_num),
            'month_abbreviation': calendar.month_abbr[cdate.month],  # Jun
            'month_name': calendar.month_name[cdate.month],  # June
            'year2': year[2:],
            'year4': year,
            'quarter_name': quarter.name,
            'quarter_number': quarter.number,
            'year_quarter': quarter.year_quarter,
            'year_month_number': f"{month_of_year_num}/{year}",
            'year_month_abbreviation': f"{calendar.month_abbr[cdate.month]} {year}",
        }

        date_rows.append(row)  # save our row
        cdate = cdate + d  # add one day to the current date
        date_key += 1  # increment our primary key by one

   

    keys  = list(date_rows[0].keys())
    values = [list(r.values()) for r in date_rows]

    

    return({'columns': keys, 'values': values})

def generate_dim_time():
    """
    Generate a dimension table for time with hour, minute, second breakdown.
    Returns a list of dictionaries representing the time dimension.
    """

    columns = ['time_value', 'hour24', 'hour12', 'minutes', 'seconds', 'am_pm']
    values = []
    time_key = 1

    for hour in range(0, 24):
        for minute in range(0, 60):
            for second in range(0, 60):
                v = [
                    time_key,
                    f"{hour:02}:{minute:02}:{second:02}",
                    hour,
                    hour if hour <= 12 else hour - 12,
                    minute,
                    second,
                    'AM' if hour < 12 else 'PM'
                ]
                values.append(v)
                time_key += 1
    values.append([
        -1,
        "00:00:00",
        100,
        100, 
        100,
        100,
        'UK'
    ])
    return({'columns': columns, 'values': values})
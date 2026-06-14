import datetime

def parse_and_inspect_date(date_str):
    try:
        up_time = datetime.datetime.strptime(date_str,  "%Y-%m-%d")
        return up_time
    except ValueError:
        return None
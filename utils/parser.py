from ics import Calendar
from datetime import datetime, timedelta


def time_foramter(time_str: str):
    time_obj = datetime.fromisoformat(time_str) + timedelta(hours=3)

    formatted_time = time_obj.strftime("%H:%M")
    formatted_day = time_obj.strftime("%d %B %Y")

    return (formatted_time, formatted_day)


def take_schedule():
    time_tables = {}
    with open("data\calendar.ics", encoding="utf-8") as ics_text:
        calendar = Calendar(ics_text.read())
        for time_line in calendar.timeline.today():
            str_time = time_foramter(str(time_line.begin))[0]
            str_name = str(time_line.name)
            time_tables[str_name] = str_time

    today_date = datetime.today()
    month = today_date.strftime("%d %B")
    schedule = f"{month}\n\n"
    for lesson in time_tables:
        time = time_tables[lesson]
        schedule += f"{time}  |  {lesson}\n"

    return schedule

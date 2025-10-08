from time import sleep
import icalendar
from config import CALENDAR_URL
import requests
from datetime import datetime, timezone
# import asyncio

HOUR_IN_SEC = 60 * 60

def is_future_event(event):
  return event.get('STATUS') != 'CANCELLED' and event.start > datetime.now(timezone.utc)

def open_zoom():
  pass

def main():
  while True:
    response = requests.get(CALENDAR_URL)
    calendar = icalendar.Calendar.from_ical(response.content)

    # next_event = min(filter(is_future_event, calendar.events), key=lambda event: event.start)
    next_event = sorted(filter(is_future_event, calendar.events), key=lambda event: event.start)[2]
    until_next_event = (next_event.start - datetime.now(timezone.utc)).total_seconds()

    print(next_event)

    sleep_until = min(until_next_event, HOUR_IN_SEC * 5)

    print(f'Sleeping for {sleep_until} seconds...')
    sleep(sleep_until)

if __name__ == '__main__':
  main()
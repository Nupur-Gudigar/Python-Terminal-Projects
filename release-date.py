import datetime

release_date = datetime.date(2026,2,27)
days_since = datetime.date.today() - release_date

print(f"It's been {days_since.days} days since the release of your fav game: Resident Evil Requiem.")
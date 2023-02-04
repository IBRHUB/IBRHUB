from datetime import date

START = date(2009, 1, 7)

today = date.today()
years = today.year - START.year
months = today.month - START.month

print(f"Uptime: {years} years, {months} months")

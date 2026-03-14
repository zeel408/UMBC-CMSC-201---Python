"""
file: day_of_the_week.py
author:zeel
date:9/22/23
section:44
email:zeelp1@umbc.edu
description :As an additional challenge I want you to also get the suffix right, so for instance, if the day is 1, 21 then it should say "1st" and "21st".  If it is 2nd or 22nd, you should use the 'nd' suffix, and if the day is 3 or 23 you should add 'rd' as the suffix.  Otherwise the suffix should be 'th'.  
"""
date = int(input("what day of sept 2023 is it?"))

if date < 1 or date>30:
    print(f"that day {date} is out of range, you must enter a number between 1 and 3")
else:
    if date % 10 == 1 and date!=11:
        suffix ="st"
    elif date % 10 == 2 and date!=12:
        suffix="nd"
    elif day % 10 == 3 and day !=13:
        suffix="rd"
    else:
        suffix="th"

    week=["friday", "saturday", "sunday" , "monday", "tuesday", "wednesday", "thursday"]
    weeks=week[(date-1) % 7]
print(f"september {date}{suffix} is a {weeks}")

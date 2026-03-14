"""
file: day_of_the_week.py
author: zeel
section: 44
date: 9/29/23
description : As an additional challenge I want you to also get the suffix right, so for instance, if the day is 1, 21 then it should say "1st" and "21st".  If it is 2nd or 22nd, you should use the 'nd' suffix, and if the day is 3 or 23 you should add 'rd' as the suffix.  Otherwise the suffix should be 'th'.
"""
day_week= ["friday" , "saturday", "sunday", "monday", "tuesday", "wednesday", "thursday"]

day=int(input("what day of september 2023 is it ?"))
if 1 <= day <= 30:
    if day in [1,21]:
        suffix="st"
    elif day in [2,22]:
        suffix= "nd"
    elif day in [3, 23]:
        suffix ="rd"
    else:
        suffix= "th"
    day_of_the_week=day_week[day % 7-1]

    print(f"september {day}{suffix} is a {day_of_the_week}")
else:
    print(f"that day {day} is out of range , you must enter a number between 1 and 30")
    
    

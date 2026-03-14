
"""
file: detector.py
author: zeel patel
date: 9/25/23
section: 44
email:: zeelp1@umbc.edu
description: 
We're going to approximate this by assuming that if two vowels are next to each other then they produce a diphthong.  So even though it may not always be a perfect match our goal is to detect pairs of vowels. 
"""
diphthongs= input(" tell me the word you wish to check for diphthongs?:")
diphthongs = diphthongs.lower()
num_diphthongs = 0
prev_chara = ''
for character in diphthongs:
    if character in 'aeiouy':
        if prev_chara in 'aeiouy' and prev_chara !='q':
            num_diphthongs += 1
        prev_chara = character
print(f'The number of diphthongs in "{diphthongs}" is {num_diphthongs}.')



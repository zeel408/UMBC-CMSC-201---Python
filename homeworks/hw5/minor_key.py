"""
file: minor_key.py
author: zeel patel
date: 10/19/23
section: 44
email: zeelp1@umbc.edu
description:Here is a list of musical notes, written with flats (rather than sharps):C, D♭, D, E♭, E, F, G♭, G, A♭, A, B♭, B, C (in the next octave) Observe that not all notes have flats, i.e. C flat is actually B which is not ablack key on the piano for instance.  
"""
# funstion to get started 
musical_notes = ['C', 'D\u266d', 'D', 'E\u266d', 'E', 'F', 'G\u266d', 'G', 'A\u266d', 'A', 'B\u266d','b']
new_list=[1, .5, 1, 1, .5, 1.5, .5]#list given 
def minor_key (note):
    if "flat" in note:
       a=note.split()
       a1="\u266d"#for the flat 
       note=a[0] + a1
    if note in musical_notes:
        for i in range(len(musical_notes)):
            if musical_notes[i]==note:
                index=i
        list_b=[]
        list_b.append(note)
        for i in range(len(new_list)):
            index2=(index + i )% len(musical_notes)
            list_b.append(musical_notes[index2])
        return list_b
    
if __name__=='__main__':
    user_input=input("enter a starting note (C,D flat):" )
    while user_input != "quit":
        list_a= minor_key(user_input)
        print(list_a)
        user_input=input("enter a starting note (C,D flat):" )
    # for the out put results 
    

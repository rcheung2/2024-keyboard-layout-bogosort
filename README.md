# 2024-keyboard-layout-bogosort
This was an archived project from around June 2024, found in my OneDrive. Images of various File Explorer windows were added under "archive-time-notes" to show date modified timestamps.

The project is essentially bogosort applied to keyboard layouts. It randomizes the layout, counts same-finger bigrams, and records the layout if the count has reduced compared to the current best (lowest) score.

# Other Notes

Throughout this document, "SFB" will be used to refer to same-finger bigrams, which are pairs of letters that are typed using the same finger two times in a row.

There is a folder named "old layouts" which holds output files from past runs. They will have to be moved from "runnable py files" to this folder manually if you want future runs saved there. There are two types of files stored here:
- "best_score.txt" stores a number, which is the current lowest SFB count for that run.
- "layouts.txt" will store the layouts that previously held the lowest SFB count within that run.

# How to Use

There are three runnable files stored in "runnable py files":
- "(main) layout SFB analyzer with dictionary.py": it will randomly generate keyboard layouts and test them, without needing input. (this is the main keyboard layout bogosort option)
- "layout SFB analyzer with dictionary (input and oneshot).py": You will enter your own keyboard layout, and it will test that layout.
- "(old, non-dict) layout SFB analyzer.py": an old version of the layout SFB analyzer, which uses the corpus itself, which in this case is the monkeytype english 5k list. (it was created before the bigram frequency dictionary was made)

# Quick Start Guide

0. Download and extract the .zip file of this repository.
1. Open the folder "runnable py files"
2. Open "(main) layout SFB analyzer with dictionary.py" in a text editor.
3. Modify the "fingerlist" on line 55 if desired. (More details under the "Fingerlist Notes" section)
4. Run the Python script as long as desired. It should keep finding keyboard layouts with lower SFB counts over time, but the chance of an improvement for each attempt decreases the longer it runs.

# Fingerlist Notes

The following line within the code contains the fingerlist:

```fingerlist = [1, 2, 3, 4, 4, 7, 7, 8, 9, 1, 2, 3, 4, 4, 7, 7, 8, 9, 10, 1, 2, 5, 5, 5, 7, 7]```

To make the program simpler at the time it was made, the fingerlist assumes a Colemak-shaped layout. The layout would look like this when arranged similarly to a keyboard:

[ 1][ 2][ 3][ 4][ 4][ 7][ 7][ 8][ 9]

 [ 1][ 2][ 3][ 4][ 4][ 7][ 7][ 8][ 9][10]
 
  [ 1][ 2][ 5][ 5][ 5][ 7][ 7]

You can add line breaks at specific positions within the list to make it easier to edit. Afterwards, the line will look like this:

```
fingerlist = [
1, 2, 3, 4, 4, 7, 7, 8, 9,
1, 2, 3, 4, 4, 7, 7, 8, 9, 10,
1, 2, 5, 5, 5, 7, 7
]
```

The way you would assign numbers to fingers is arbitrary because for this program, it will not affect SFB counts. The fingerlist I made for this uses these assignments:
1. Left pinky
2. Left ring
3. Left middle
4. Left index
5. Left thumb
6. Right thumb
7. Right index
8. Right middle
9. Right pinky

# Missing features that were identified

1. A non-bogosort keyboard layout optimization algorithm
2. More complicated metrics than just SFB counts on the entire corpus
3. Handling punctuation
4. An easier way to input the fingerlist without having to edit the .py file directly
5. Being able to use keyboard layouts that are not Colemak-shaped

Note: QWERTY-shaped layouts are somewhat compatible, as long as you put the finger that would press QWERTY's P position as the 19th element in the list. This can be done with ```fingerlist[18] = 10``` (where you replace 10 with the finger ID you want it to be) but it may be simple enough to just treat the 10th (last) item on the second row of the fingerlist as if it were on the top row.

# Motivation

This was more of a fun theoretical exercise than an attempt at finding a practical keyboard layout. I find that impromptu typing tests on other people's computers tend to use QWERTY, and public computers (such as work, school, library, etc.) need it as well, at least for password entry. For my personal case, improving technique (lower tension, better accuracy, alternative fingerings, etc.) with QWERTY benefits those situations more and takes less time than maintaining QWERTY alongside another layout. I have also found that using the left thumb for various keys on the QWERTY bottom row, along with the "D" key occasionally, improves efficiency enough for practical purposes along with alternative fingerings. I have not yet found an alternate layout that puts letters on the top row to accommodate a similar hand position since they tend to prefer the home row. For other people with different priorities, alternate layouts may be easier to learn well enough to get ergonomic benefits without having to learn as many alternative fingerings.


# 2024-keyboard-layout-bogosort
This was an archived project from around June 2024, found in my OneDrive. Images of various File Explorer windows were added under "archive-time-notes" to show date modified timestamps.

The project is essentially bogosort applied to keyboard layouts. It randomizes the layout, counts same-finger bigrams, and records the layout if the count has reduced compared to the current best (lowest) score.

Note: throughout this document, "SFB" will be used to refer to same-finger bigrams, which are pairs of letters that are typed using the same finger two times in a row.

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

Number assignment is arbitrary because for this program, it will not affect SFB counts. The fingerlist I made for this uses these assignments:
1. Left pinky
2. Left ring
3. Left middle
4. Left index
5. Left thumb
6. Right thumb
7. Right index
8. Right middle
9. Right pinky

# How to Use

Alongside the runnable files stored in "runnable py files", there are also two old .txt files named "best_score.txt" and "layouts.txt", which serve as an example of what outputs will look like.
- "best_score.txt" stores a number, which is the current lowest SFB count.
- "layouts.txt" will store the layouts that previously held the lowest SFB count.

There are three runnable files:
- "(main) layout SFB analyzer with dictionary.py": it will randomly generate keyboard layouts and test them, without needing input. (this is the main keyboard layout bogosort option)
- "layout SFB analyzer with dictionary (input and oneshot).py": You will enter your own keyboard layout, and it will test that layout.
- "(old, non-dict) layout SFB analyzer.py": an old version of the layout SFB analyzer, which uses the corpus itself. (it was created before the bigram frequency dictionary was made)

# Missing features

1. A non-bogosort keyboard layout optimization algorithm
2. More complicated metrics than just SFB counts on the entire corpus
3. Handling punctuation
4. Being able to use keyboard layouts that are not Colemak-shaped

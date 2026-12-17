#the bigram dictionary is based on the english 5k list from monkeytype

bigram_dictionary = {'ab': 96, 'ba': 74, 'an': 309, 'nd': 188, 'do': 52, 'on': 621, 'bi': 59, 'il': 158, 'li': 229, 'it': 279, 'ty': 110, 'bl': 106, 'le': 312, 'bo': 61, 'ol': 127, 'is': 257, 'sh': 107, 'or': 345, 'rt': 138, 'ti': 548, 'io': 397, 'ou': 197, 'ut': 104, 'ov': 56, 've': 263, 'br': 46, 'ro': 208, 'oa': 28, 'ad': 117, 'bs': 24, 'se': 268, 'en': 526, 'nc': 179, 'ce': 252, 'nt': 419, 'so': 95, 'lu': 54, 'te': 482, 'el': 208, 'ly': 209, 'rb': 14, 'st': 365, 'tr': 190, 'ra': 325, 'ac': 170, 'ct': 191, 'su': 133, 'ur': 181, 'rd': 55, 'bu': 44, 'un': 151, 'da': 63, 'us': 151, 'ca': 174, 'de': 285, 'em': 142, 'mi': 133, 'ic': 262, 'my': 10, 'cc': 47, 'er': 593, 'at': 475, 'ep': 69, 'pt': 50, 'ta': 210, 'es': 250, 'ss': 176, 'si': 241, 'ib': 46, 'ci': 119, 'id': 107, 'al': 368, 'll': 163, 'co': 338, 'om': 155, 'mm': 39, 'mo': 97, 'od': 53, 'mp': 108, 'pa': 119, 'ny': 22, 'pl': 96, 'hm': 6, 'me': 224, 'di': 194, 'in': 610, 'ng': 247, 'to': 131, 'gl': 19, 'cu': 80, 'um': 63, 'mu': 30, 'ul': 106, 'la': 186, 'cy': 28, 'sa': 70, 'ed': 176, 'ch': 129, 'hi': 105, 'ie': 76, 'ev': 79, 'ck': 56, 'kn': 9, 'no': 88, 'ow': 73, 'wl': 6, 'dg': 10, 'ge': 141, 'cq': 2, 'qu': 59, 'ui': 46, 'ir': 102, 're': 582, 'cr': 76, 'os': 84, 'iv': 125, 'va': 63, 'vi': 93, 'tu': 93, 'ua': 55, 'ap': 89, 'dd': 15, 'na': 137, 'dr': 32, 'eq': 22, 'dh': 2, 'he': 147, 'dj': 3, 'ja': 6, 'ju': 22, 'tm': 12, 'dm': 10, 'ni': 122, 'sc': 65, 'op': 77, 'du': 43, 'lt': 43, 'dv': 13, 'ag': 89, 'rs': 67, 'vo': 32, 'oc': 61, 'th': 167, 'et': 139, 'af': 21, 'ff': 43, 'fa': 62, 'ai': 120, 'fe': 78, 'ec': 187, 'fo': 77, 'fr': 39, 'ft': 20, 'rm': 63, 'ma': 164, 'rn': 44, 'oo': 72, 'rw': 7, 'wa': 52, 'ar': 330, 'ds': 12, 'ga': 54, 'ns': 140, 'gg': 8, 'gr': 74, 'go': 24, 'ee': 104, 'ri': 267, 'ah': 3, 'ea': 224, 'im': 99, 'rc': 40, 'rl': 22, 'ne': 200, 'rp': 16, 'po': 134, 'lb': 3, 'be': 82, 'ei': 35, 'lc': 5, 'oh': 4, 'ho': 114, 'ig': 100, 'gn': 34, 'nm': 8, 'ik': 11, 'ke': 68, 'gh': 67, 'ht': 44, 'eg': 56, 'dl': 24, 'ia': 97, 'lo': 152, 'lm': 9, 'gs': 3, 'lr': 2, 'dy': 21, 'ls': 7, 'ug': 33, 'og': 39, 'nu': 28, 'lw': 2, 'ay': 48, 'ys': 14, 'am': 75, 'eu': 6, 'az': 8, 'ze': 31, 'zi': 2, 'mb': 39, 'as': 168, 'gy': 11, 'yz': 1, 'ry': 102, 'nk': 25, 'kl': 5, 'nn': 34, 'oy': 21, 'ye': 19, 'yi': 4, 'ym': 11, 'ot': 94, 'sw': 13, 'we': 50, 'ip': 54, 'nx': 2, 'xi': 15, 'yb': 4, 'yo': 12, 'yt': 4, 'yw': 3, 'wh': 35, 'gi': 56, 'iz': 31, 'pp': 55, 'tl': 49, 'pe': 166, 'au': 37, 'ud': 30, 'oi': 31, 'pr': 201, 'ox': 4, 'rg': 39, 'gu': 35, 'ue': 56, 'ms': 5, 'rr': 68, 'cl': 69, 'if': 59, 'fi': 95, 'tw': 10, 'wo': 37, 'rk': 33, 'ha': 101, 'sk': 21, 'sl': 30, 'sp': 107, 'pi': 63, 'sm': 27, 'sy': 21, 'yl': 3, 'hl': 6, 'ph': 37, 'tt': 46, 'ey': 17, 'uc': 51, 'mn': 4, 'av': 31, 'aw': 20, 'wf': 1, 'fu': 51, 'wk': 1, 'kw': 2, 'by': 10, 'kd': 2, 'kg': 1, 'ki': 33, 'ku': 2, 'up': 46, 'ak': 33, 'eb': 18, 'tb': 4, 'hr': 17, 'ef': 60, 'ld': 34, 'eh': 11, 'lf': 14, 'yc': 8, 'hy': 19, 'hd': 3, 'za': 8, 'ok': 25, 'yf': 1, 'wn': 18, 'kf': 3, 'kt': 3, 'fl': 34, 'db': 3, 'dc': 2, 'ws': 5, 'ru': 62, 'ub': 35, 'bb': 6, 'uf': 9, 'lk': 6, 'uy': 2, 'pu': 39, 'nv': 35, 'rv': 33, 'tc': 12, 'cd': 1, 'nl': 12, 'ao': 2, 'ek': 6, 'rf': 13, 'hu': 25, 'fy': 15, 'sr': 3, 'of': 27, 'ps': 9, 'mf': 4, 'ex': 96, 'nf': 39, 'nq': 4, 'sn': 4, 'xt': 22, 'uo': 5, 'py': 7, 'yr': 2, 'zy': 2, 'ew': 23, 'iq': 4, 'wd': 3, 'pb': 1, 'yn': 4, 'bt': 5, 'pm': 2, 'lv': 11, 'nw': 3, 'oz': 2, 'wi': 45, 'vd': 1, 'hq': 1, 'cs': 6, 'nh': 7, 'nj': 8, 'jo': 13, 'ya': 5, 'nr': 3, 'hn': 5, 'yd': 2, 'xa': 7, 'xc': 17, 'xe': 8, 'xh': 2, 'xo': 1, 'xp': 34, 'ml': 1, 'tn': 4, 'ix': 9, 'hc': 2, 'gm': 2, 'ez': 2, 'iu': 5, 'eo': 14, 'ob': 40, 'dn': 5, 'df': 2, 'dp': 1, 'wt': 1, 'fw': 1, 'dw': 3, 'dq': 1, 'vy': 1, 'lp': 3, 'pf': 1, 'hw': 3, 'zo': 2, 'sb': 2, 'yp': 5, 'ln': 3, 'lg': 1, 'je': 13, 'np': 3, 'ts': 8, 'zz': 2, 'sd': 5, 'gd': 1, 'wy': 1, 'gt': 4, 'ih': 1, 'ky': 4, 'ux': 1, 'xu': 3, 'aj': 2, 'tp': 4, 'ax': 8, 'gf': 1, 'tg': 1, 'sq': 4, 'hb': 3, 'rh': 4, 'bj': 4, 'bv': 2, 'fs': 1, 'td': 2, 'tf': 5, 'xy': 2, 'yg': 1, 'ka': 3, 'oe': 7, 'ej': 3, 'oj': 2, 'uz': 1, 'zl': 1, 'ko': 2, 'gb': 1, 'sf': 8, 'ii': 1, 'bm': 2, 'ks': 2, 'tv': 1, 'pc': 1, 'pd': 1, 'pg': 1, 'pw': 1, 'uu': 1, 'wp': 1, 'vu': 2, 'dt': 1, 'kp': 1, 'wr': 7}

freq_dict = {'e':1202, 't':910, 'a':812, 'o':768, 'i':731, 'n':695, 's':628, 'r':602, 'h':592, 'd':432, 'l':398, 'u':288, 'c':271, 'm':261, 'f':230, 'y':211, 'w':209, 'g':203, 'p':182, 'b':149, 'v':111, 'k':69, 'x':17, 'q':11, 'j':10, 'z':7, ' ':2000}

import random

target_txt = "layouts.txt"

def print_txt(text):
    with open(target_txt, "a", encoding="utf-8") as f:
        print(text, file=f)

def update_score(text):
    with open ("best_score.txt", "w") as f:
        print(text, file=f)

def read_score():
    with open("best_score.txt", "r") as f:
        number = int(f.read())
    return number

def layout_export():
    print_txt(layout[0:9])
    print_txt(layout[9:19])
    print_txt(layout[19:26])
    print_txt("")
    
def finger_detect(letter):
    # returns a number based on which finger the letter input is assigned to
    # is used for every pair of letters to calculate SFB
    # used the left to right notation when placing both hands palm down
    if letter in f1:
        return 1
    if letter in f2:
        return 2
    if letter in f3:
        return 3
    if letter in f4:
        return 4
    if letter in f5:
        return 5
    if letter in f6:
        return 6
    if letter in f7:
        return 7
    if letter in f8:
        return 8
    if letter in f9:
        return 9
    if letter in f10:
        return 10

fingerlist = [1, 2, 3, 4, 4, 7, 7, 8, 9, 1, 2, 3, 4, 4, 7, 7, 8, 9, 10, 1, 2, 5, 5, 5, 7, 7]

def gen_f_lists():
    f1 = []
    f2 = []
    f3 = []
    f4 = []
    f5 = []
    f6 = [" "]
    f7 = []
    f8 = []
    f9 = []
    f10 = []

    for counter in range(0,len(layout)):
        if fingerlist[counter] == 1:
            f1.append(layout[counter])

        if fingerlist[counter] == 2:
            f2.append(layout[counter])

        if fingerlist[counter] == 3:
            f3.append(layout[counter])

        if fingerlist[counter] == 4:
            f4.append(layout[counter])

        if fingerlist[counter] == 5:
            f5.append(layout[counter])

        if fingerlist[counter] == 7:
            f7.append(layout[counter])

        if fingerlist[counter] == 8:
            f8.append(layout[counter])

        if fingerlist[counter] == 9:
            f9.append(layout[counter])

        if fingerlist[counter] == 10:
            f10.append(layout[counter])

    return f1, f2, f3, f4, f5, f6, f7, f8, f9, f10

# the goal represents the previous SFB count
# when it comes time to, import it from the outside file
goal = 1

sfb_total = goal + 1

attempt_counter = 0

while sfb_total >= goal:

    attempt_counter += 1

    holder1 = " "
    holder2 = " "

    continue_flag = 0


    while 1+1 == 2:
        temp_flag = 1
        
        layout = "".join(set(str(input("Enter a 26 letter string."))))
        
        while not len(layout) == 26:
        
            layout = "".join(set(str(input("Try again. (26 letters needed)"))))

        fl = gen_f_lists()

        for item in fl:
            total_freq = 0
            for letter in item:
                total_freq += freq_dict[letter]
            if total_freq < 690:
                temp_flag = 0

        continue_flag = temp_flag

        if continue_flag == 1:
            break
    
    f1 = fl[0]
    f2 = fl[1]
    f3 = fl[2]
    f4 = fl[3]
    f5 = fl[4]
    f6 = fl[5]
    f7 = fl[6]
    f8 = fl[7]
    f9 = fl[8]
    f10 = fl[9]

    sfb_counter = 0

    for item in bigram_dictionary.keys():
        if finger_detect(item[0]) == finger_detect(item[1]):
            sfb_counter += bigram_dictionary[item]

    sfb_total = sfb_counter

    sfb_record = read_score()

    if sfb_counter < sfb_record:
        message = "attempt number " + str(attempt_counter) + ", result: " + str(sfb_counter) + " SFBs"
        print(message)
        print_txt(message)        
        sfb_record = sfb_counter
        layout_export()
        update_score(sfb_record)
    else:
        print("SFBs:", sfb_counter)
        print()
    

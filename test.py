"""
A   Video Name              0
B   Duration                1
C   Video Publish Date      2

D   Subtitle Type           3
E   First Date Sub Used     4
F   Sub Lang All Time       5
G   Sub Views All Time      6
H   Sub Watchtime All Time  7
I   Sub Avg View Time AllT  8

J   Sub Lang 1 yr           9
K   Sub Views 1 yr          10
L   Sub Watchtime 1 yr      11
M   Sub Avg ViewT 1 yr      12

N   Sub Lang 90 d           13
O   Sub Views 90 d          14
P   Sub Watchtime 90 d      15
Q   Sub Avg ViewT 90 d      16

R   Sub Lang 28 d           17
S   Sub Views 28 d          18
T   Sub Watchtime 28 d      19
U   Sub Avg ViewT 28 d      20

"""

import csv

import csv
import os

def writeHead(filename):
    fieldnames = [
        "Video Name", "Duration", "Video Publish Date", "Subtitle Type",
        "First Date Subtitle Used", "Subtitle Language (All Time)",
        "Subtitle Views (All Time)", "Subtitle Watchtime (All Time)",
        "Subtitle Avg View Duration (All Time)", "Subtitle Language (Last 1 Year)",
        "Subtitle Views (Last 1 Year)", "Subtitle Watchtime (Last 1 Year)",
        "Subtitle Avg View Duration (Last 1 Year)", "Subtitle Language (Last 90 Days)",
        "Subtitle Views (Last 90 Days)", "Subtitle Watchtime (Last 90 Days)",
        "Subtitle Avg View Duration (Last 90 Days)", "Subtitle Language (Last 28 Days)",
        "Subtitle Views (Last 28 Days)", "Subtitle Watchtime (Last 28 Days)",
        "Subtitle Avg View Duration (Last 28 Days)"
    ]

    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(fieldnames)



def writeFile(data):
    with open('output.csv', 'a', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(data)

def getTitles(file, titles):
    with open(file, newline='') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if row[0] not in titles and row[0] != 'Video Name':
                titles.append(row[0])

def sortData(file, title):
    dataB = []
    dataG = []
    with open(file, newline='') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if title == row[0]:
                dataB.append(row)
    
    dataG.append(dataB[0])
    dataG.append(dataB[1])
    dataB.pop(0)
    dataB.pop(0)
    
    counter = 2
    lang = {}
    for entry in dataB:
        if entry[5] not in lang and entry[5] != '':
            lang[entry[5]] = counter
            dataG.append([entry[0], entry[1], entry[2], entry[3], entry[4], entry[5], entry[6], entry[7], entry[8],'','','','','','','','','','','',''])
            counter = counter + 1
        elif entry[5] in lang:
            dataG[lang[entry[5]]][3] = entry[3]
            dataG[lang[entry[5]]][4] = entry[4]
            dataG[lang[entry[5]]][5] = entry[5]
            dataG[lang[entry[5]]][6] = entry[6]
            dataG[lang[entry[5]]][7] = entry[7]
            dataG[lang[entry[5]]][8] = entry[8]
    
    for entry in dataB:
        if entry[9] not in lang and entry[9] != '':
             lang[entry[9]] = counter
             dataG.append([entry[0], entry[1], entry[2],'','','','','','', entry[9], entry[10], entry[11], entry[12],'','','','','','','',''])
             counter = counter + 1
        elif entry[9] in lang:
            dataG[lang[entry[9]]][9] = entry[9]
            dataG[lang[entry[9]]][10] = entry[10]
            dataG[lang[entry[9]]][11] = entry[11]
            dataG[lang[entry[9]]][12] = entry[12]
    
    for entry in dataB:
        if entry[13] not in lang and entry[13] != '':
             lang[entry[13]] = counter
             dataG.append([entry[0], entry[1], entry[2],'','','','','','','', '', '', '',entry[13],entry[14],entry[15],entry[16],'','','',''])
             counter = counter + 1
        elif entry[13] in lang:
            dataG[lang[entry[13]]][13] = entry[13]
            dataG[lang[entry[13]]][14] = entry[14]
            dataG[lang[entry[13]]][15] = entry[15]
            dataG[lang[entry[13]]][16] = entry[16]

    for entry in dataB:
        if entry[17] not in lang and entry[17] != '':
             lang[entry[17]] = counter
             dataG.append([entry[0], entry[1], entry[2],'','','','','','','', '', '', '','','','','',entry[17],entry[18],entry[19],entry[20]])
             counter = counter + 1
        elif entry[17] in lang:
            dataG[lang[entry[17]]][17] = entry[17]
            dataG[lang[entry[17]]][18] = entry[18]
            dataG[lang[entry[17]]][19] = entry[19]
            dataG[lang[entry[17]]][20] = entry[20]


    writeFile(dataG)



if __name__ == "__main__":
    titles = []
    file = 'real.csv'
    getTitles(file, titles)
    writeHead('output.csv')
    for title in titles:
        sortData(file,title)


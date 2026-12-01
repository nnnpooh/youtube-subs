import os

import yt_dlp

# List of URLs to download subtitles from
# INPUT_DATA = [
# {
#     "url": "https://youtu.be/F71vNGEhNFI",
#     "prefix": "fs69",
#     "title": "meta_framework_part1",
#     "sub_langs": ["th"],
# },
# {
#     "url": "https://youtu.be/U__MyuixFdU",
#     "prefix": "fs69",
#     "title": "meta_framework_part2",
#     "sub_langs": ["th"],
# },
# {
#     "url": "https://youtu.be/TWuV9gqU8Jo?si=rz6cP6cM6rR1GqCc",
#     "prefix": "fs69",
#     "title": "auth_part1",
#     "sub_langs": ["th"],
# },
# {
#     "url": "https://youtu.be/gYq3zK78Dik",
#     "prefix": "fs69",
#     "title": "mpa_spa_htmx",
#     "sub_langs": ["th"],
# },
# ]

# INPUT_DATA = [
#     {
#         "url": "https://youtu.be/4EQy4l_QQxg?si=D9hGFbxJBQxQef7L",
#         "prefix": "it69",
#         "title": "01_Introduction",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/oZMseb6Nvv4?si=nDplQI-JxB9XklnH",
#         "prefix": "it69",
#         "title": "02_HTML",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/8jmNbpEg4OE?si=s-5-K_H1WH9yZlRr",
#         "prefix": "it69",
#         "title": "03_CSS (Part 1)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/iSvfLNxKB5s?si=808Q_XGs3HMtvoAu",
#         "prefix": "it69",
#         "title": "04_CSS (Part 2)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/jQFJ4ArAeY0?si=FbJv5ss7zjRnmM15",
#         "prefix": "it69",
#         "title": "05_CSS (Part 3)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/4PaIOahwH2Y?si=zQmSMarKRwZNNVUw",
#         "prefix": "it69",
#         "title": "06_JavaScript",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/W_xbxdrJHFI?si=CsTe7B6yRmSXcv0z",
#         "prefix": "it69",
#         "title": "07_TypeScript (Part 1)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/XQ08NqC3VIc?si=5vmbwWo8kGKNBwfk",
#         "prefix": "it69",
#         "title": "08_TypeScript (Part 2)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/YNaKVy8Q3-w?si=3Q5qOOonrot3Mtt5",
#         "prefix": "it69",
#         "title": "09_DOM (Part 1)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/V6m_RDDNzGE?si=VLQBhtgDcTRSxmAx",
#         "prefix": "it69",
#         "title": "10_DOM (Part 2)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/kE6sGoq0fFQ?si=WFQKJM-ukuEAcWyK",
#         "prefix": "it69",
#         "title": "11_DOM (Part 3)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/eGBgFNkfFqg?si=IX2UOM-bYtQWTnyM",
#         "prefix": "it69",
#         "title": "12_DOM (Part 4)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/HKWScX7rruc?si=kxXMDHca4NkOReM7",
#         "prefix": "it69",
#         "title": "13_Vue.js (Part 1)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/zaeEu2GB00M?si=6nBtBmo98gZolODV",
#         "prefix": "it69",
#         "title": "14_Vue.js (Part 2)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/1LhO9nc3oss?si=_Z4u-gUhgFEtPd9J",
#         "prefix": "it69",
#         "title": "15_Vue.js Basics (Part 1)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/usaV7z7Y3rs?si=_cjyjDjn7UbgMeSY",
#         "prefix": "it69",
#         "title": "16_Vue.js Basics (Part 2)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/oSs4QzskYws?si=2Eq0807f7P9clP-x",
#         "prefix": "it69",
#         "title": "17_Data Fetching",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/S05CxRLl8B0?si=UWIBu58NEpy0s4Hz",
#         "prefix": "it69",
#         "title": "18_Supabase Setup",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/uohDCtXiyGA?si=PYJZCWOv9iXMvy4B",
#         "prefix": "it69",
#         "title": "19_Database (Part 1)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/cTA7CWlt-JY?si=V3rEwqcX81M95LPu",
#         "prefix": "it69",
#         "title": "20_Database (Part 2)",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/8YH-O6o2Lsw?si=SZxggkr5Z3VJPIYK",
#         "prefix": "it69",
#         "title": "21_Database (Part 3) - Todo Display App",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/6mOLmvu-SHc?si=HlpNIYabp1uBC2O3",
#         "prefix": "it69",
#         "title": "22_Database (Part 4) - Todo with Add and Delete Features",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://youtu.be/JR9KwsTXIGE?si=-_D_dMBrFJ905x3A",
#         "prefix": "it69",
#         "title": "23_Database (Part 5) - Full CRUD Todo",
#         "sub_langs": ["en"],
#     },
# ]


# INPUT_DATA = [
#     {
#         "url": "https://www.youtube.com/watch?v=eBijj-MDKnQ",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): Introduction",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=gpApXF-Er9c",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): ERPNext - Accounting and Purchase",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=DyglMefNdzc",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): ERPNext - Sales and Inventory",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=oIDoiBEIyow",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): ERPNext - Manufacturing (Part 1)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=aOMY4xTgPOY",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): ERPNext - Manufacturing (Part 2)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=mD-tV5jn5I0",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): Node-Red Introduction",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=3cnZApAP4AM",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): Node-Red - MQTT and Dashboard (In Class)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=L4pYbLgbTIw",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Node-Red - MQTT (Additional Materials)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=zHUn8t8N9F0",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Dashboard (Full)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=t2ApIHD4fQU",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Telegram Notification",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=HwwmK-GId7Q",
#         "prefix": "ps68",
#         "title": "Prodsup 67: Mock Sensor",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=OLO1jHivgSo",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): IoT Sensor",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=Jc9rkzG_P6I",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Context - Basics",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=8QLJ357A4iM",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Cloud Database (InfluxDB)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=mJNZKFydysQ",
#         "prefix": "ps68",
#         "title": "Prodsup 67: Useful Nodes - Filter, Delay, Complete Nodes",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=2QSlQaAlMdY",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Context - Advanced 1 - Counter",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=jBZPnOAZZgo",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Context - Advanced 2 - ON/OFF",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=GSc0A7PlxhU",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Context - Advanced 3 - Selection",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=A78daNs8AC8",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): Integration - ERPNext - Node-RED (Basic)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=QLzVnqZK2ZA",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Integration - ERPNext - Node-RED (Advanced)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=OjyVeqPZlRY",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Self Hosting Node-RED",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=N-NioJMhnvY",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Local Tunnel",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=0KDSsAM5unk",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Local Tunnel - Installing LocalXpose CLI using Chocolatey (Windows)",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=db8ncauY8bU",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Image Classification in Node-RED",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=pMnHL4NKRcA",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (All): Object Detection in Node-RED",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=OOCRvRobJjM",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): Project",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=lssbZGlU_Xs",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): Project - Demo",
#         "sub_langs": ["th"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=XtLvfliwhzg",
#         "prefix": "ps68",
#         "title": "Prodsup 68 (001): Context (In-Class)",
#         "sub_langs": ["th"],
#     },
# ]

# INPUT_DATA = [
#     {
#         "url": "https://www.youtube.com/watch?v=vTZTveRSVTc",
#         "prefix": "sa69",
#         "title": "Introduction to ERPNext",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=XpyRqJ77iHA",
#         "prefix": "sa69",
#         "title": "ERPNext - Accounting Module",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=YFik4PwmoTc",
#         "prefix": "sa69",
#         "title": "ERPNext - Purchase",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=MFIMyU9m5CY",
#         "prefix": "sa69",
#         "title": "ERPNext - Sales",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=CBln5WA53tI",
#         "prefix": "sa69",
#         "title": "Project",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=3jIfyINWESM",
#         "prefix": "sa69",
#         "title": "Stock-Inventory Module",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=EWoCnCAm2nY",
#         "prefix": "sa69",
#         "title": "Manufacturing Module",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=JlVzttx2PBA",
#         "prefix": "sa69",
#         "title": "HRMS Module",
#         "sub_langs": ["en"],
#     },
#     {
#         "url": "https://www.youtube.com/watch?v=qMrVEimuhk0",
#         "prefix": "sa69",
#         "title": "Custom DocType and WebForm",
#         "sub_langs": ["en"],
#     },
# ]

INPUT_DATA = [
    {
        "url": "https://www.youtube.com/watch?v=Smpu9lj0y1I",
        "prefix": "ida68",
        "title": "Introduction and Python Installation",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=NSX1cum5itk",
        "prefix": "ida68",
        "title": "Python Installation (Mac)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=-nrsk_Vi8Kc",
        "prefix": "ida68",
        "title": "Python Basics (Part 1)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=wm4CMds9SJ8",
        "prefix": "ida68",
        "title": "Python Basics (Part 2)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=bV7SVwa7Uj0",
        "prefix": "ida68",
        "title": "Basic Python (Part 1-6) - Class and Object (2)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=gi0y90mdXyc",
        "prefix": "ida68",
        "title": "Basic Python (Part 2-2) - Pandas",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=QonidyI-iu4",
        "prefix": "ida68",
        "title": "Basic Python (Part 2-3) - Pandas (cont)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=zLVDW37SZvA",
        "prefix": "ida68",
        "title": "Basic Python (Part 2-4) - Matplotlib",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=-t7lz79m_Nw",
        "prefix": "ida68",
        "title": "Data Processing with Pandas - Missing Values",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=md0R_ymDqbY",
        "prefix": "ida68",
        "title": "Data Processing with Pandas - De-Duplication, Filtering, and Sorting",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=6z7VbG-5cq4",
        "prefix": "ida68",
        "title": "Data Processing with Pandas - Grouping and Apply",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=fQKvfAKq07I",
        "prefix": "ida68",
        "title": "Data Processing with Pandas - Merge",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=mTldYjTaAW0",
        "prefix": "ida68",
        "title": "Looker Studio",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=4lzI1RzrWgo",
        "prefix": "ida68",
        "title": "Project",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=59vEGlfNzBo",
        "prefix": "ida68",
        "title": "Data Processing with Pandas - Pivot-Melt",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=bNrEI9jJS1I",
        "prefix": "ida68",
        "title": "Data Processing with Pandas - Pivot-Melt (Correction)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=L-j4x7v85Cc",
        "prefix": "ida68",
        "title": "Data Visualization with Python",
        "sub_langs": ["en"],
    },
    {
        "url": "https://www.youtube.com/watch?v=wXbYgzJrZMw",
        "prefix": "ida68",
        "title": "Data Processing Examples",
        "sub_langs": ["en"],
    },
]
OUTPUT_FOLDER = "./src/output"

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

for i, data in enumerate(INPUT_DATA):
    URL = data["url"]
    PREFIX = data["prefix"]
    TITLE = data["title"]
    SUB_LANGS = data["sub_langs"]

    ydl_opts = {
        "writeautomaticsub": True,
        "skip_download": True,
        "subtitleslangs": SUB_LANGS,
        "outtmpl": f"{OUTPUT_FOLDER}/{PREFIX}_{i + 1:02d}_{TITLE}.%(ext)s",
        "js_runtimes": {"node": {}},
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([URL])

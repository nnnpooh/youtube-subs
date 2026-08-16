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

INPUT_DATA = [
    {
        "url": "https://youtu.be/4EQy4l_QQxg?si=D9hGFbxJBQxQef7L",
        "prefix": "it69",
        "title": "01_Introduction",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/oZMseb6Nvv4?si=nDplQI-JxB9XklnH",
        "prefix": "it69",
        "title": "02_HTML",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/8jmNbpEg4OE?si=s-5-K_H1WH9yZlRr",
        "prefix": "it69",
        "title": "03_CSS (Part 1)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/iSvfLNxKB5s?si=808Q_XGs3HMtvoAu",
        "prefix": "it69",
        "title": "04_CSS (Part 2)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/jQFJ4ArAeY0?si=FbJv5ss7zjRnmM15",
        "prefix": "it69",
        "title": "05_CSS (Part 3)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/4PaIOahwH2Y?si=zQmSMarKRwZNNVUw",
        "prefix": "it69",
        "title": "06_JavaScript",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/W_xbxdrJHFI?si=CsTe7B6yRmSXcv0z",
        "prefix": "it69",
        "title": "07_TypeScript (Part 1)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/XQ08NqC3VIc?si=5vmbwWo8kGKNBwfk",
        "prefix": "it69",
        "title": "08_TypeScript (Part 2)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/YNaKVy8Q3-w?si=3Q5qOOonrot3Mtt5",
        "prefix": "it69",
        "title": "09_DOM (Part 1)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/V6m_RDDNzGE?si=VLQBhtgDcTRSxmAx",
        "prefix": "it69",
        "title": "10_DOM (Part 2)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/kE6sGoq0fFQ?si=WFQKJM-ukuEAcWyK",
        "prefix": "it69",
        "title": "11_DOM (Part 3)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/eGBgFNkfFqg?si=IX2UOM-bYtQWTnyM",
        "prefix": "it69",
        "title": "12_DOM (Part 4)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/HKWScX7rruc?si=kxXMDHca4NkOReM7",
        "prefix": "it69",
        "title": "13_Vue.js (Part 1)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/zaeEu2GB00M?si=6nBtBmo98gZolODV",
        "prefix": "it69",
        "title": "14_Vue.js (Part 2)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/1LhO9nc3oss?si=_Z4u-gUhgFEtPd9J",
        "prefix": "it69",
        "title": "15_Vue.js Basics (Part 1)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/usaV7z7Y3rs?si=_cjyjDjn7UbgMeSY",
        "prefix": "it69",
        "title": "16_Vue.js Basics (Part 2)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/oSs4QzskYws?si=2Eq0807f7P9clP-x",
        "prefix": "it69",
        "title": "17_Data Fetching",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/S05CxRLl8B0?si=UWIBu58NEpy0s4Hz",
        "prefix": "it69",
        "title": "18_Supabase Setup",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/uohDCtXiyGA?si=PYJZCWOv9iXMvy4B",
        "prefix": "it69",
        "title": "19_Database (Part 1)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/cTA7CWlt-JY?si=V3rEwqcX81M95LPu",
        "prefix": "it69",
        "title": "20_Database (Part 2)",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/8YH-O6o2Lsw?si=SZxggkr5Z3VJPIYK",
        "prefix": "it69",
        "title": "21_Database (Part 3) - Todo Display App",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/6mOLmvu-SHc?si=HlpNIYabp1uBC2O3",
        "prefix": "it69",
        "title": "22_Database (Part 4) - Todo with Add and Delete Features",
        "sub_langs": ["en"],
    },
    {
        "url": "https://youtu.be/JR9KwsTXIGE?si=-_D_dMBrFJ905x3A",
        "prefix": "it69",
        "title": "23_Database (Part 5) - Full CRUD Todo",
        "sub_langs": ["en"],
    },
]

OUTPUT_FOLDER = "./src/output"

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

for data in INPUT_DATA:
    URL = data["url"]
    PREFIX = data["prefix"]
    TITLE = data["title"]
    SUB_LANGS = data["sub_langs"]

    ydl_opts = {
        "writeautomaticsub": True,
        "skip_download": True,
        "subtitleslangs": SUB_LANGS,
        "outtmpl": f"{OUTPUT_FOLDER}/{PREFIX}_{TITLE}.%(ext)s",
        "js_runtimes": {"node": {}},
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([URL])

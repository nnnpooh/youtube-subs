import os

import yt_dlp

# List of URLs to download subtitles from
INPUT_DATA = [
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
    # {
    #     "url": "https://youtu.be/uohDCtXiyGA",
    #     "prefix": "it69",
    #     "title": "database_part1",
    #     "sub_langs": ["en"],
    # },
    {
        "url": "https://youtu.be/cTA7CWlt-JY",
        "prefix": "it69",
        "title": "database_part2",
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

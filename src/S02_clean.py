import glob
import os
import re

INPUT_FOLDER = "./src/output"
OUTPUT_FOLDER = "./src/output_clean"

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)


def clean_vtt(content: str) -> str:
    text_lines = []

    for line in content.split("\n"):
        line = line.strip()

        # Skip WEBVTT header and metadata lines
        if re.match(r"^WEBVTT|^Kind:|^Language:", line):
            continue

        # Skip timestamp lines: "00:00:06.550 --> 00:00:06.560 align:start position:0%"
        if re.match(r"^\d{2}:\d{2}:\d{2}\.\d{3} --> ", line):
            continue

        if not line:
            continue

        # Remove inline timing tags: <00:00:01.839><c> and </c>
        line = re.sub(r"<\d{2}:\d{2}:\d{2}\.\d{3}>", "", line)
        line = re.sub(r"</?c>", "", line)
        # Remove any remaining HTML-like tags
        line = re.sub(r"<[^>]+>", "", line)

        line = line.strip()
        if line:
            text_lines.append(line)

    # YouTube auto-captions build up word-by-word, so consecutive lines are often
    # prefixes of the next line. Keep only the final (longest) version of each group.
    deduplicated = []
    for i, line in enumerate(text_lines):
        if i + 1 < len(text_lines) and text_lines[i + 1].startswith(line):
            continue
        deduplicated.append(line)

    return "\n".join(deduplicated)


vtt_files = glob.glob(f"{INPUT_FOLDER}/*.vtt")

if not vtt_files:
    print(f"No .vtt files found in {INPUT_FOLDER}")
else:
    for vtt_file in vtt_files:
        with open(vtt_file, "r", encoding="utf-8") as f:
            content = f.read()

        cleaned = clean_vtt(content)

        # e.g. "fs69_meta_framework_part1.th.vtt" -> "fs69_meta_framework_part1.th.txt"
        basename = os.path.basename(vtt_file)
        output_name = re.sub(r"\.vtt$", ".txt", basename)
        output_path = os.path.join(OUTPUT_FOLDER, output_name)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(cleaned)

        print(f"Cleaned: {basename} -> {output_name}")

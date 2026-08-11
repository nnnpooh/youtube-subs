# YouTube Subtitles Pipeline

This project downloads YouTube subtitles, cleans the caption text, and generates AI-powered summaries for video descriptions.

## What it does

The workflow consists of three steps:

1. Download Thai auto-generated subtitles from predefined YouTube videos.
2. Clean the VTT caption files into plain text.
3. Summarize the cleaned transcription using Google Gemini and save the result as a markdown-friendly description.

## Project structure

- src/S01_download.py: downloads subtitle files from YouTube.
- src/S02_clean.py: removes timestamps, headers, and noisy caption formatting.
- src/S03_summarize.py: summarizes the cleaned transcript using Gemini.
- src/output/: raw subtitle files in VTT format.
- src/output_clean/: cleaned plain text transcripts.
- src/output_summarize/: generated summaries.

## Requirements

- Python 3.13+
- A Google Gemini API key

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -e .
   ```

3. Create a .env file in the project root with your API key:

   ```env
   API_KEY=your_google_gemini_api_key
   ```

## Usage

Run the scripts in order:

```bash
python src/S01_download.py
python src/S02_clean.py
python src/S03_summarize.py
```

## Notes

- The download step is configured for two example videos and downloads Thai subtitles.
- The summary prompt requests both Thai and English summaries, limited to 5000 characters and formatted with markdown.
- Existing summary files are skipped automatically to avoid overwriting previous results.

## Example output

The repository generates files such as:

- src/output/fs69_meta_framework_part1.th.vtt
- src/output_clean/fs69_meta_framework_part1.th.txt
- src/output_summarize/fs69_meta_framework_part1.th.txt

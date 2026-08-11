import glob
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("API_KEY")

if not api_key:
    raise ValueError(
        "API_KEY not found in environment variables. Please check your .env file."
    )

client = genai.Client(api_key=api_key)

for m in client.models.list():
    print(m.name)


INPUT_FOLDER = "./src/output_clean"
OUTPUT_FOLDER = "./src/output_summarize"

PROMPT = """Can you summarize this transcription for Youtube VDO description. 
- I need summary English only. 
- Summarize content in bullets. There are can several groups.
- Please limit the summary to less than 5000 characters.
- Please use markdown syntax. Note that the double asterisks (**X**) does not work.  Use only single asterisks (*X*) for bold text instead. The list syntax works. Angle brackets aren't allowed
- Please do not use angle brackets (<>) in the summary. Do not use arrow like this (->) too.
"""

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

txt_files = glob.glob(f"{INPUT_FOLDER}/*.txt")

if not txt_files:
    print(f"No .txt files found in {INPUT_FOLDER}")
else:
    for txt_file in txt_files:
        basename = os.path.basename(txt_file)
        output_path = os.path.join(OUTPUT_FOLDER, basename)

        if os.path.exists(output_path):
            print(f"Skipping (already summarized): {basename}")
            continue

        with open(txt_file, "r", encoding="utf-8") as f:
            transcription = f.read()

        print(f"Summarizing: {basename} ...")

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=PROMPT + transcription,
        )

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(response.text)

        print(f"  -> Saved to {output_path}")

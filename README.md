# Concert Companion Finder

A CS410 app for finding a concert buddy. Choose a concert and enter your music interests and preferences to get up to five matching profiles. The three concerts and 30 profiles are fictional.

[Tutorial video](https://mediaspace.illinois.edu/media/t/1_2rto1c9h)

## Run it

Use Python 3.12. Open a terminal in the project folder.

Ubuntu / WSL / macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open http://localhost:5000. Try Bayou Indie Night with `indie rock near stage early`. Keep the terminal open while using the app. Press Ctrl+C to stop it.

## How it works

`data.json` stores the sample concerts and profiles. Flask shows the form and results using `templates/index.html`.

`app.py` lowercases the text, splits it into words, and removes common words. Profiles and searches use the same steps. The rank-bm25 library ranks profiles using matching words, how often they appear, how common they are across profiles, and profile length. The app keeps matches for the selected concert and shows up to five with positive scores.

## Testing

Ubuntu/WSL/macOS: `.venv/bin/python evaluate.py`

Windows: `.\.venv\Scripts\python.exe evaluate.py`

The script contains five searches and lists which profiles count as relevant. Precision@5 is the number of relevant results divided by five. Empty slots count as zero.

The first three searches scored 1.00 each. `quiet back coffee` scored 0.20, and `upfront beforehand` scored 0.00. The average was **0.64**.

The quiet/back/coffee search has only one fully relevant profile, which appears first. The last search fails because the profiles say "near the stage" and "arrive early." BM25 misses the different wording. These fictional examples test search results, not whether real people would get along.

Tested with Python 3.12 in Ubuntu/WSL and a Windows browser.

Libraries: Flask and rank-bm25. AI helped draft the code, sample data, evaluation examples, and README.

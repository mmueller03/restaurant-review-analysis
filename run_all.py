"""Run every phase in order: profile, clean, score, validate, build findings."""
import subprocess
import sys
from pathlib import Path

import nltk

nltk.download("vader_lexicon", quiet=True)
here = Path(__file__).resolve().parent / "scripts"
for step in ["01_profile_raw_data.py", "02_clean_reviews.py", "03_score_and_tag.py",
             "04_validate.py", "05_build_findings.py"]:
    print(f"\n=== {step} ===")
    subprocess.run([sys.executable, str(here / step)], check=True, cwd=here)

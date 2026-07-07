from faker import Faker
import pandas as pd
import random
from pathlib import Path

fake = Faker("fi_FI")

OUTPUT_DIR = Path("data")
OUTPUT_DIR.mkdir(exist_ok=True)

athletes = []

for athlete_id in range(1, 6):
    gender_code = random.choice(["M", "F"])

    if gender_code == "M":
        first_name = fake.first_name_male()
    else:
        first_name = fake.first_name_female()

    athlete = {
        "athlete_id": athlete_id,
        "first_name": first_name,
        "last_name": fake.last_name(),
        "birth_year": random.randint(1970, 2008),
        "gender_code": gender_code
    }

    athletes.append(athlete)

df = pd.DataFrame(athletes)

output_path = OUTPUT_DIR / "athletes.csv"
df.to_csv(output_path, index=False, encoding="utf-8")

print(f"CSV luotu: {output_path}")
print(df)
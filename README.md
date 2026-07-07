# faker-athletes-csv

Small Python project for generating synthetic athlete data with Faker and exporting it to a CSV file.

## What it does

The script creates 5 fake athletes with the following fields:

- `athlete_id`
- `first_name`
- `last_name`
- `birth_year`
- `gender_code`

The output file is saved as:

```text
data/athletes.csv
```

## Project structure

```text
faker-athletes-csv/
├── create_athletes.py
├── requirements.txt
└── data/
```

## Requirements

Install dependencies with:

```bash
pip install -r requirements.txt
```

Required packages:

```text
Faker
pandas
```

## Usage

Run the script:

```bash
python create_athletes.py
```

Example output:

```csv
athlete_id,first_name,last_name,birth_year,gender_code
1,Antti,Korhonen,1991,M
2,Laura,Nieminen,1987,F
3,Mikko,Laine,2001,M
4,Sanna,Hämäläinen,1995,F
5,Emilia,Heikkinen,2004,F
```

## Notes

The generated names use the Finnish Faker locale `fi_FI`.

The data is synthetic and intended for testing, demos, and learning purposes.

import json
from csv import DictReader
from io import TextIOWrapper
from zipfile import ZipFile
from pathlib import Path


# =========================
# File paths (portable)
# =========================
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

BANKS_PATH = DATA_DIR / "banks.json"
ZIP_PATH = DATA_DIR / "wi.zip"


# =========================
# Static lookup tables
# =========================
race_lookup = {
    "1": "American Indian or Alaska Native",
    "2": "Asian",
    "21": "Asian Indian",
    "22": "Chinese",
    "23": "Filipino",
    "24": "Japanese",
    "25": "Korean",
    "26": "Vietnamese",
    "27": "Other Asian",
    "3": "Black or African American",
    "4": "Native Hawaiian or Other Pacific Islander",
    "41": "Native Hawaiian",
    "42": "Guamanian or Chamorro",
    "43": "Samoan",
    "44": "Other Pacific Islander",
    "5": "White",
}


# =========================
# Load bank metadata
# =========================
with open(BANKS_PATH, encoding="utf-8") as f:
    banks = json.load(f)


class Applicant:
    def __init__(self, age, race):
        self.age = age
        self.race = set()

        for r in race:
            if r in race_lookup:
                self.race.add(race_lookup[r])

    def lower_age(self):
        if self.age.startswith(">") or self.age.startswith("<"):
            return int(self.age[1:])

        return int(self.age.split("-")[0])

    def __lt__(self, other):
        return self.lower_age() < other.lower_age()

    def __repr__(self):
        races = sorted(list(self.race))
        return f"Applicant('{self.age}', {races})"

    def __str__(self):
        return self.__repr__()


class Loan:
    def __init__(self, values):
        self.loan_amount = self.float_extract(values, "loan_amount")
        self.property_value = self.float_extract(values, "property_value")
        self.interest_rate = self.float_extract(values, "interest_rate")

        self.applicants = []

        applicant_races = []

        for i in range(1, 6):
            key = f"applicant_race-{i}"

            if key in values and values[key] != "":
                applicant_races.append(values[key])

        self.applicants.append(
            Applicant(values["applicant_age"], applicant_races)
        )

        co_age = values.get("co-applicant_age", "NA")

        if co_age not in ["NA", "", "9999"]:
            co_races = []

            for i in range(1, 6):
                key = f"co-applicant_race-{i}"

                if key in values and values[key] != "":
                    co_races.append(values[key])

            self.applicants.append(
                Applicant(co_age, co_races)
            )

    def float_extract(self, values, attr):
        val = values.get(attr, "")

        if val in ["Exempt", "NA", ""]:
            return -1

        num = float(val)

        if num.is_integer():
            return int(num)

        return num

    def yearly_amounts(self, yearly_payment):
        assert self.interest_rate > 0
        assert self.loan_amount > 0

        amt = self.loan_amount

        while amt > 0:
            yield amt

            amt += amt * (self.interest_rate / 100)
            amt -= yearly_payment

    def __str__(self):
        return "<Loan: {}% on ${:.1f} with {} applicant(s)>".format(
            self.interest_rate,
            float(self.loan_amount),
            len(self.applicants)
        )

    def __repr__(self):
        return self.__str__()


class Bank:
    def __init__(self, name):
        self.name = name
        self.lei = None
        self.loans = []

        for bank in banks:
            if bank["name"] == name:
                self.lei = bank["lei"]
                break

        if self.lei is None:
            raise ValueError("Bank not found in banks.json")

        with ZipFile(ZIP_PATH) as z:
            with z.open("wi.csv") as f:

                reader = DictReader(
                    TextIOWrapper(
                        f,
                        encoding="utf-8"
                    )
                )

                for row in reader:
                    if row["lei"] == self.lei:
                        self.loans.append(
                            Loan(row)
                        )

    def __len__(self):
        return len(self.loans)

    def __getitem__(self, idx):
        return self.loans[idx]
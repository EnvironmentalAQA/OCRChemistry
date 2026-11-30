"""Hand-checked topics for real OCR questions the keyword rules miss or misplace.
Key = item id from data/past.json ("<paper>-<series>-<question><part>")."""

OVERRIDES = {
    "01-NOV20-6": ["amount-of-substance"],
    "01-JUN22-2": ["amount-of-substance"],
    "02-JUN19-6": ["haloalkanes"],
    "02-NOV21-9": ["amines", "carbon-carbon"],
    "02-JUN22-8": ["amount-of-substance"],
    "02-JUN23-5": ["organic-basics"],
    "03-JUN19-1b": ["atomic-structure"],
    "03-NOV20-4c": ["practical-skills"],
    "03-JUN23-1g": ["halogens"],
    "02-JUN24-17b": ["alcohols"],
    "01-JUN23-21a": ["redox-electrode"],
    "01-JUN18-20d": ["redox-electrode", "practical-skills"],
    "03-JUN18-2a": ["rates", "amount-of-substance"],
}

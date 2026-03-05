
DATASET_PROMPT = """
Generate 100 fashion product samples.

Each sample must include the attributes INSIDE the description.

Example:

Description: Midnight blue silk evening gown with a sleek silhouette.
object: dress
color: midnight blue
material: silk
pattern: solid

Return JSON with fields:
description
object
color
material
pattern

Return ONLY a JSON array.
"""

EXTRACTION_PROMPT = """
You are an information extraction system.

Extract the following attributes from the description:
object
color
material
pattern

Return JSON only.

Description:
"""

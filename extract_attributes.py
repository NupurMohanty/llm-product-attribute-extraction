
import json
import re
from tqdm import tqdm
from openai import OpenAI
from prompts import EXTRACTION_PROMPT

client = OpenAI()

def extract_json(text):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group()
    return None

def extract():

    with open("dataset.json") as f:
        dataset = json.load(f)

    predictions = []

    for item in tqdm(dataset):

        description = item["description"]
        prompt = EXTRACTION_PROMPT + description

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        output = response.choices[0].message.content

        # DEBUG: print raw response
        print("\nRAW LLM OUTPUT:\n", output)

        json_text = extract_json(output)

        if json_text:
            try:
                pred = json.loads(json_text)
            except:
                pred = {}
        else:
            pred = {}

        predictions.append({
            "description": description,
            "true": item,
            "predicted": pred
        })

    with open("predictions.json", "w") as f:
        json.dump(predictions, f, indent=4)

    print("Predictions generated:", len(predictions))


if __name__ == "__main__":
    extract()

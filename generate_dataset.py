
import json
import re
from openai import OpenAI
from prompts import DATASET_PROMPT

client = OpenAI()

def extract_json(text):
    match = re.search(r"\[.*\]", text, re.DOTALL)
    if match:
        return match.group()
    return None

def generate_dataset():

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": DATASET_PROMPT}],
        temperature=0.7
    )

    data = response.choices[0].message.content

    json_data = extract_json(data)

    if json_data is None:
        print("Could not extract JSON")
        print(data)
        return

    dataset = json.loads(json_data)

    with open("dataset.json", "w") as f:
        json.dump(dataset, f, indent=4)

    print("Dataset generated:", len(dataset))

if __name__ == "__main__":
    generate_dataset()

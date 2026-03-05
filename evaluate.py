
import json
from sklearn.metrics import accuracy_score, f1_score

ATTRIBUTES = ["object", "color", "material", "pattern"]

# normalization dictionaries
COLOR_MAP = {
    "navy blue": "blue",
    "sky blue": "blue",
    "light blue": "blue",
    "dark blue": "blue",
    "crimson": "red",
    "maroon": "red",
    "scarlet": "red",
    "ivory": "white",
    "off white": "white"
}

OBJECT_MAP = {
    "shirt": "t-shirt",
    "tshirt": "t-shirt",
    "tee": "t-shirt",
    "gown": "dress",
    "evening gown": "dress"
}


def normalize(attr, value):

    if value is None:
        return None

    if isinstance(value, list):
        value = value[0]

    value = str(value).lower().strip()

    if attr == "color":
        value = COLOR_MAP.get(value, value)

    if attr == "object":
        value = OBJECT_MAP.get(value, value)

    return value


def evaluate():

    with open("predictions.json") as f:
        data = json.load(f)

    print("Total samples:", len(data))

    for attr in ATTRIBUTES:

        y_true = []
        y_pred = []

        for item in data:

            true_val = normalize(attr, item["true"].get(attr))
            pred_val = normalize(attr, item["predicted"].get(attr))

            if true_val is None or pred_val is None:
                continue

            y_true.append(true_val)
            y_pred.append(pred_val)

        print("\nAttribute:", attr)
        print("Samples evaluated:", len(y_true))

        if len(y_true) == 0:
            print("No valid predictions")
            continue

        acc = accuracy_score(y_true, y_pred)

        try:
            f1 = f1_score(y_true, y_pred, average="macro")
        except:
            f1 = "N/A"

        print("Accuracy:", acc)
        print("F1 Score:", f1)


if __name__ == "__main__":
    evaluate()

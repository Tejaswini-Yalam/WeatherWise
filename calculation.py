import csv
import math
from datetime import datetime
from pathlib import Path

DATASET_PATH = Path(__file__).resolve().parent / "dataset.csv"

REQUIRED_COLUMNS = {
    "date",
    "precipitation",
    "temp_max",
    "temp_min",
    "wind",
    "weather"
}


def parse_date(value):
    value = str(value).strip()

    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(value, fmt).timestamp()
        except ValueError:
            continue

    raise ValueError("Invalid date format. Use YYYY-MM-DD.")


def gini(labels):

    if not labels:
        return 0

    counts = {}

    for label in labels:
        counts[label] = counts.get(label, 0) + 1

    total = len(labels)

    return 1 - sum(
        (count / total) ** 2
        for count in counts.values()
    )


def best_split(rows):

    parent_labels = [row[1] for row in rows]

    parent_impurity = gini(parent_labels)

    best_gain = 0
    best_feature = None
    best_threshold = None

    for feature in range(len(rows[0][0])):

        values = sorted({
            row[0][feature] for row in rows
        })

        for left_value, right_value in zip(
            values, values[1:]
        ):

            threshold = (left_value + right_value) / 2

            left = [
                row for row in rows
                if row[0][feature] <= threshold
            ]

            right = [
                row for row in rows
                if row[0][feature] > threshold
            ]

            if not left or not right:
                continue

            left_impurity = gini([
                row[1] for row in left
            ])

            right_impurity = gini([
                row[1] for row in right
            ])

            weighted_impurity = (
                len(left) / len(rows) * left_impurity
                +
                len(right) / len(rows) * right_impurity
            )

            gain = parent_impurity - weighted_impurity

            if gain > best_gain:
                best_gain = gain
                best_feature = feature
                best_threshold = threshold

    return best_feature, best_threshold, best_gain


def majority_label(labels):

    counts = {}

    for label in labels:
        counts[label] = counts.get(label, 0) + 1

    return max(counts, key=counts.get)


def build_tree(rows, depth=0, max_depth=4):

    labels = [row[1] for row in rows]

    if len(set(labels)) == 1:
        return labels[0]

    if depth >= max_depth or len(rows) < 2:
        return majority_label(labels)

    feature, threshold, gain = best_split(rows)

    if feature is None or gain <= 0:
        return majority_label(labels)

    left = [
        row for row in rows
        if row[0][feature] <= threshold
    ]

    right = [
        row for row in rows
        if row[0][feature] > threshold
    ]

    return {
        "feature": feature,
        "threshold": threshold,
        "left": build_tree(left, depth + 1, max_depth),
        "right": build_tree(right, depth + 1, max_depth)
    }


def predict(tree, values):

    if not isinstance(tree, dict):
        return tree

    if values[tree["feature"]] <= tree["threshold"]:
        return predict(tree["left"], values)

    return predict(tree["right"], values)


def load_dataset():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            "dataset.csv not found. Keep it beside weather.py."
        )

    rows = []

    with open(
        DATASET_PATH,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        headers = {
            name.strip().lower()
            for name in (reader.fieldnames or [])
            if name
        }

        missing = REQUIRED_COLUMNS - headers

        if missing:
            raise ValueError(
                "Missing CSV columns: " + ", ".join(sorted(missing))
            )

        for raw in reader:

            row = {
                (key or "").strip().lower():
                (value or "").strip()
                for key, value in raw.items()
            }

            try:

                if not row["weather"]:
                    continue

                date_value = parse_date(row["date"])

                precipitation = float(row["precipitation"])
                temp_max = float(row["temp_max"])
                temp_min = float(row["temp_min"])
                wind = float(row["wind"])

                if precipitation < 0 or wind < 0:
                    continue

                features = [
                    date_value,
                    math.sqrt(precipitation),
                    temp_max,
                    temp_min,
                    math.sqrt(wind)
                ]

                rows.append((features, row["weather"]))

            except (ValueError, KeyError):
                continue

    if not rows:
        raise ValueError(
            "No valid weather records found in dataset.csv."
        )

    return rows


def process_inputs(inputs):

    if len(inputs) != 5:
        raise ValueError("Please provide all five inputs.")

    try:

        values = [
            parse_date(inputs[0]),
            math.sqrt(float(inputs[1])),
            float(inputs[2]),
            float(inputs[3]),
            math.sqrt(float(inputs[4]))
        ]

    except (ValueError, TypeError) as error:
        raise ValueError(
            "Please enter valid date and weather values."
        ) from error

    if float(inputs[1]) < 0 or float(inputs[4]) < 0:
        raise ValueError(
            "Precipitation and wind cannot be negative."
        )

    if float(inputs[3]) > float(inputs[2]):
        raise ValueError(
            "Minimum temperature cannot exceed maximum temperature."
        )

    training_data = load_dataset()

    tree = build_tree(training_data, max_depth=4)

    return predict(tree, values)
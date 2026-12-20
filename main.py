import os

# One yolk, chili crisp, starchy water: instant silk sauce.
LINE = "Whisk 1 egg yolk, 2 teaspoons chili crisp, and 3 spoonfuls of hot noodle water, then toss 30 seconds until strands turn glossy, silky, spicy, and cling like restaurant noodles."


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

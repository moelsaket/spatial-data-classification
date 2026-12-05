"""Usage: python -m gisclassify data.csv column [-k 5]"""
import argparse
import csv

from .analysis import compare, describe, recommend


def main():
    parser = argparse.ArgumentParser(prog="gisclassify")
    parser.add_argument("csv_file")
    parser.add_argument("column")
    parser.add_argument("-k", type=int, default=5, help="number of classes")
    args = parser.parse_args()

    with open(args.csv_file, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if args.column not in (reader.fieldnames or []):
            parser.error(f"column '{args.column}' not found")
        cells = [(row[args.column] or "").strip() for row in reader]
    try:
        values = [float(c) for c in cells if c]
        results = compare(values, args.k)
        summary = describe(values)
    except ValueError as error:
        parser.error(str(error))

    print("DATA")
    for key, value in summary.items():
        print(f"  {key}: {value:.4g}")
    skipped = len(cells) - len(values)
    if skipped:
        print(f"  skipped empty cells: {skipped}")
    print("\nMETHODS")
    for name, result in results.items():
        if "error" in result:
            print(f"  {name}: not applicable ({result['error']})")
            continue
        print(f"  {name}  GVF={result['gvf']:.3f}")
        print("    upper bounds:", ", ".join(f"{b:.6g}" for b in result["breaks"]))
        print("    counts:", result["counts"])
    method, reason = recommend(values)
    print(f"\nSUGGESTED START: {method}\n  {reason}")


if __name__ == "__main__":
    main()

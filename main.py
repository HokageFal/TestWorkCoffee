import argparse
import csv
import sys
from tabulate import tabulate

from reports import REPORTS


def read_files(file_paths):
    data = []
    for path in file_paths:
        try:
            with open(path, newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data.extend(reader)
        except FileNotFoundError:
            print(f"File not found: {path}")
            sys.exit(1)
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)

    args = parser.parse_args()

    if args.report not in REPORTS:
        print(f"Unknown report: {args.report}")
        sys.exit(1)

    data = read_files(args.files)
    report_func = REPORTS[args.report]

    result = report_func(data)

    print(tabulate(result, headers=["Student", "Median coffee spent"], tablefmt="github"))


if __name__ == "__main__":
    main()

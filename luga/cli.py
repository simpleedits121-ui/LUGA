import argparse

from .report import report
from .scanner import scan

def main():
    parser = argparse.ArgumentParser(prog="luga")
    subparsers = parser.add_subparsers(dest="cmd", required=True)

    scan_parser = subparsers.add_parser("scan")
    scan_parser.add_argument("path")
    scan_parser.add_argument("--db", default="luga.db")

    report_parser = subparsers.add_parser("report")
    report_parser.add_argument("--db", default="luga.db")

    args = parser.parse_args()
    if args.cmd == "scan":
        print("Scan complete:", scan(args.path, args.db))
    else:
        report(args.db)

if __name__ == "__main__":
    main()

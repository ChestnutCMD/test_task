import argparse
import sys
from tabulate import tabulate
from file_reader import read_csv_files
from report_generator import ReportGenerator


def main():
    parser = argparse.ArgumentParser(description='Generate reports from product CSV files')
    parser.add_argument('--files', nargs='+', required=True, help='List of CSV files to process')
    parser.add_argument('--report', required=True, help='Type of report to generate')

    args = parser.parse_args()

    try:
        data = read_csv_files(args.files)

        generator = ReportGenerator()
        report_data = generator.generate_report(args.report, data)

        if report_data:
            headers = report_data[0].keys() if report_data else []
            print(tabulate(report_data, headers='keys', tablefmt='simple'))
        else:
            print("No data to display")

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

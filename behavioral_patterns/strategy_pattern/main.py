import json
from abc import ABC, abstractmethod


class ReportFormatStrategy(ABC):
    @abstractmethod
    def generate(self, data: list[dict]) -> str:
        pass

    @abstractmethod
    def get_file_extension(self) -> str:
        pass


class PDFFormatStrategy(ReportFormatStrategy):
    def generate(self, data: list[dict]) -> str:
        report = "PDF REPORT\n"
        report += "=" * 50 + "\n"
        for item in data:
            report += f"| {item['name']:20} | {item['value']:10} |\n"
        report += "=" * 50 + "\n"
        report += "End of PDF Report"
        return report

    def get_file_extension(self) -> str:
        return "pdf"


class ExcelFormatStrategy(ReportFormatStrategy):
    def generate(self, data: list[dict]) -> str:
        report = "EXCEL REPORT\n"
        report += "-" * 50 + "\n"
        report += "Name\tValue\n"
        for item in data:
            report += f"{item['name']}\t{item['value']}\n"
        report += "-" * 50 + "\n"
        return report

    def get_file_extension(self) -> str:
        return "xlsx"


class CSVFormatStrategy(ReportFormatStrategy):
    def generate(self, data: list[dict]) -> str:
        report = "name,value\n"
        for item in data:
            report += f"{item['name']},{item['value']}\n"
        return report

    def get_file_extension(self) -> str:
        return "csv"


class JSONFormatStrategy(ReportFormatStrategy):
    def generate(self, data: list[dict]) -> str:
        return json.dumps(data, indent=2)

    def get_file_extension(self) -> str:
        return "json"


class HTMLFormatStrategy(ReportFormatStrategy):
    def generate(self, data: list[dict]) -> str:
        report = "<html>\n<body>\n"
        report += "<h1>HTML REPORT</h1>\n"
        report += "<table border='1'>\n"
        report += "  <tr><th>Name</th><th>Value</th></tr>\n"
        for item in data:
            report += f"  <tr><td>{item['name']}</td><td>{item['value']}</td></tr>\n"
        report += "</table>\n"
        report += "</body>\n</html>"
        return report

    def get_file_extension(self) -> str:
        return "html"


class ReportGenerator:
    def __init__(self, data: list[dict], strategy: ReportFormatStrategy = None):
        self.data = data
        self.strategy = strategy

    def set_strategy(self, strategy: ReportFormatStrategy) -> None:
        self.strategy = strategy

    def generate_report(self) -> str:
        if self.strategy is None:
            raise ValueError("No report format strategy set")
        return self.strategy.generate(self.data)

    def save_report(self, filename: str) -> None:
        if self.strategy is None:
            raise ValueError("No report format strategy set")

        content = self.generate_report()
        extension = self.strategy.get_file_extension()

        with open(f"{filename}.{extension}", "w") as file:
            file.write(content)


if __name__ == "__main__":
    data = [
        {"name": "Sales Q1", "value": 15000},
        {"name": "Sales Q2", "value": 18000},
        {"name": "Sales Q3", "value": 22000},
        {"name": "Sales Q4", "value": 25000}
    ]

    generator = ReportGenerator(data)

    print("=== PDF FORMAT ===")
    generator.set_strategy(PDFFormatStrategy())
    print(generator.generate_report())

    print("\n" + "=" * 60 + "\n")

    print("=== CSV FORMAT ===")
    generator.set_strategy(CSVFormatStrategy())
    print(generator.generate_report())

    print("\n" + "=" * 60 + "\n")

    print("=== JSON FORMAT ===")
    generator.set_strategy(JSONFormatStrategy())
    print(generator.generate_report())

    print("\n" + "=" * 60 + "\n")

    print("=== HTML FORMAT (NEW!) ===")
    generator.set_strategy(HTMLFormatStrategy())
    print(generator.generate_report())

    print("\n" + "=" * 60 + "\n")
    generator.set_strategy(CSVFormatStrategy())
    generator.save_report("sales_report")
    print("CSV report saved successfully.")
import json
from abc import ABC, abstractmethod
import xml.etree.ElementTree as ET


class ReportGeneratorInterface(ABC):
    @abstractmethod
    def generate(self, data: dict) -> str:
        pass


class LegacyReportGenerator:
    def generate_report(self, data: dict) -> str:
        xml = "<report>\n"
        for key, value in data.items():
            xml += f"  <{key}>{value}</{key}>\n"
        xml += "</report>"
        return xml


class LegacyReportAdapter(ReportGeneratorInterface):
    def __init__(self, legacy_generator: LegacyReportGenerator):
        self.legacy_generator = legacy_generator

    def generate(self, data: dict) -> str:
        xml_report = self.legacy_generator.generate_report(data)

        root = ET.fromstring(xml_report)
        converted_data = {}

        for child in root:
            text = child.text
            try:
                if "." in text:
                    converted_data[child.tag] = float(text)
                else:
                    converted_data[child.tag] = int(text)
            except (ValueError, TypeError):
                converted_data[child.tag] = text

        return json.dumps(converted_data)


class AnalyticsDashboard:
    def display(self, json_data: str):
        data = json.loads(json_data)
        print("=== Analytics Dashboard ===")
        for key, value in data.items():
            print(f"  {key}: {value}")


def show_sales_report():
    report_generator = LegacyReportAdapter(LegacyReportGenerator())
    dashboard = AnalyticsDashboard()

    json_report = report_generator.generate({
        "total_sales": 150000,
        "orders": 1234,
        "avg_order": 121.55
    })

    dashboard.display(json_report)


def show_inventory_report():
    report_generator = LegacyReportAdapter(LegacyReportGenerator())
    dashboard = AnalyticsDashboard()

    json_report = report_generator.generate({
        "total_items": 5000,
        "low_stock": 45,
        "out_of_stock": 12
    })

    dashboard.display(json_report)


if __name__ == "__main__":
    show_sales_report()
    print()
    show_inventory_report()
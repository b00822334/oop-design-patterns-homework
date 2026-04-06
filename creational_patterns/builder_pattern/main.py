from dataclasses import dataclass


@dataclass
class Employee:
    first_name: str = ""
    last_name: str = ""
    email: str = ""
    department: str = ""
    position: str = ""
    salary: float = 0.0
    start_date: str = ""
    manager_id: int = None
    phone: str = None
    address: str = None
    emergency_contact: str = None
    has_parking: bool = False
    has_laptop: bool = False
    has_vpn_access: bool = False
    has_admin_rights: bool = False
    office_location: str = None
    contract_type: str = "permanent"


class EmployeeBuilder:
    def __init__(self):
        self.employee = Employee()

    def with_name(self, first_name: str, last_name: str):
        self.employee.first_name = first_name
        self.employee.last_name = last_name
        return self

    def with_email(self, email: str):
        self.employee.email = email
        return self

    def with_job(self, department: str, position: str, salary: float):
        self.employee.department = department
        self.employee.position = position
        self.employee.salary = salary
        return self

    def with_start_date(self, start_date: str):
        self.employee.start_date = start_date
        return self

    def with_manager(self, manager_id: int):
        self.employee.manager_id = manager_id
        return self

    def with_phone(self, phone: str):
        self.employee.phone = phone
        return self

    def with_address(self, address: str):
        self.employee.address = address
        return self

    def with_emergency_contact(self, emergency_contact: str):
        self.employee.emergency_contact = emergency_contact
        return self

    def with_equipment(self, laptop: bool = False, parking: bool = False):
        self.employee.has_laptop = laptop
        self.employee.has_parking = parking
        return self

    def with_access(self, vpn: bool = False, admin: bool = False):
        self.employee.has_vpn_access = vpn
        self.employee.has_admin_rights = admin
        return self

    def with_office_location(self, office_location: str):
        self.employee.office_location = office_location
        return self

    def with_contract_type(self, contract_type: str):
        self.employee.contract_type = contract_type
        return self

    def build(self):
        if not self.employee.first_name or not self.employee.last_name:
            raise ValueError("Name is required")
        if not self.employee.email or "@" not in self.employee.email:
            raise ValueError("Valid email is required")
        if self.employee.salary < 0:
            raise ValueError("Salary cannot be negative")

        return self.employee


class DeveloperBuilder(EmployeeBuilder):
    def __init__(self, first_name: str, last_name: str, email: str):
        super().__init__()
        self.with_name(first_name, last_name)
        self.with_email(email)
        self.with_job("Engineering", "Senior Developer", 75000)
        self.with_equipment(laptop=True, parking=False)
        self.with_access(vpn=True, admin=True)
        self.with_office_location("Paris HQ")
        self.with_contract_type("permanent")


if __name__ == "__main__":
    employee = (
        EmployeeBuilder()
        .with_name("John", "Doe")
        .with_email("john.doe@company.com")
        .with_job("Engineering", "Senior Developer", 75000)
        .with_start_date("2024-01-15")
        .with_phone("+33612345678")
        .with_equipment(laptop=True, parking=False)
        .with_access(vpn=True, admin=True)
        .with_office_location("Paris HQ")
        .with_contract_type("permanent")
        .build()
    )

    dev = DeveloperBuilder("Alice", "Martin", "alice.martin@company.com").build()

    print(employee)
    print(dev)
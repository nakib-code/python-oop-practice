class Employee:
    role = "Employee"

    def __init__(self, name, salary, employee_id=None):
        self.id = employee_id
        self.name = name
        self.salary = float(salary)

    def calculate_bonus(self):
        return 0.0

    # Method Overloading-style example
    def calculate_total_pay(self, allowance=0, overtime_pay=0):
        return (
            self.salary
            + self.calculate_bonus()
            + allowance
            + overtime_pay
        )

    def format_currency(self, amount):
        return f"${amount:,.2f}"

    def format_salary(self):
        return self.format_currency(self.salary)

    def format_bonus(self):
        return self.format_currency(self.calculate_bonus())

    def format_total_pay(self):
        return self.format_currency(self.calculate_total_pay())

    def show_details(self):
        return f"{self.role}: {self.name} | Salary: {self.format_salary()}"


class Manager(Employee):
    role = "Manager"

    # Method Overriding
    def calculate_bonus(self):
        return self.salary * 0.20

    def show_details(self):
        base_details = super().show_details()
        return f"{base_details} | Leads team and oversees projects"


class Developer(Employee):
    role = "Developer"

    # Method Overriding
    def calculate_bonus(self):
        return self.salary * 0.12

    def show_details(self):
        base_details = super().show_details()
        return f"{base_details} | Designs, writes, and maintains code"


# Mapping of roles to their corresponding child classes
ROLE_CLASSES = {
    "Manager": Manager,
    "Developer": Developer,
}


def create_employee(name, salary, role, employee_id=None):
    employee_class = ROLE_CLASSES.get(role)

    if employee_class is None:
        raise ValueError(f"Unsupported role: {role}")

    return employee_class(name=name, salary=salary, employee_id=employee_id)


def calculate_total_payroll(employees):
    return sum(employee.calculate_total_pay() for employee in employees)

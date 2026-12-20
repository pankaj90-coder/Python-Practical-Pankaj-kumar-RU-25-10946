

class Employee:

    def __init__(self, emp_id, name, department, salary):

        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(
            self.emp_id,
            self.name,
            self.department,
            self.calculate_salary()
        )


class FullTimeEmployee(Employee):

    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):

    def __init__(self, *args, hourly_rate, hours):
        super().__init__(*args)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


class Intern(Employee):

    def __init__(self, *args, stipend, attendance):
        super().__init__(*args)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance


employees = [

    FullTimeEmployee(
        101, "Aman", "IT", 30000,
        hra=6000, da=3000, bonus=2000
    ),

    PartTimeEmployee(
        102, "Riya", "Design", 0,
        hourly_rate=500, hours=40
    ),

    Intern(
        103, "Karan", "AI", 0,
        stipend=12000, attendance=0.9
    )

]

print("\nMONTHLY PAYROLL REPORT")

total = 0

for employee in employees:

    employee.display_info()
    total += employee.calculate_salary()

print("\nTotal Expenditure:", total)
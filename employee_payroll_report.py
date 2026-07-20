def format_name(name):
    return name.strip().title()


def calculate_net_salary(basic_salary, transportation, deduction):
    return basic_salary + transportation - deduction


def classify_salary(salary):
    if salary >= 10000:
        return "High"
    elif salary >= 5000:
        return "Medium"
    else:
        return "Low"


def create_employee(
    name,
    department,
    basic_salary,
    transportation,
    deduction,
    net_salary,
    category
):
    return {
        "name": name,
        "department": department,
        "basic_salary": basic_salary,
        "transportation": transportation,
        "deduction": deduction,
        "net_salary": net_salary,
        "category": category
    }


employees = []

for i in range(4):
    name = input("Name: ")
    department = input("Department: ")
    basic_salary = input("Basic salary: ")
    transportation = input("Transportation: ")
    deduction = input("Deduction: ")

    name = format_name(name)
    department = department.strip().upper()
    basic_salary = int(basic_salary)
    transportation = int(transportation)
    deduction = int(deduction)

    net_salary = calculate_net_salary(
        basic_salary,
        transportation,
        deduction
    )

    category = classify_salary(net_salary)

    employee = create_employee(
        name,
        department,
        basic_salary,
        transportation,
        deduction,
        net_salary,
        category
    )

    employees.append(employee)


for employee in employees:
    print(
        f"Employee: {employee['name']} | "
        f"Department: {employee['department']} | "
        f"Basic Salary: {employee['basic_salary']} | "
        f"Transportation: {employee['transportation']} | "
        f"Deduction: {employee['deduction']} | "
        f"Net Salary: {employee['net_salary']} | "
        f"Category: {employee['category']}"
    )


basic_salaries = []
transportations = []
deductions = []
net_salaries = []

for employee in employees:
    basic_salaries.append(employee["basic_salary"])
    transportations.append(employee["transportation"])
    deductions.append(employee["deduction"])
    net_salaries.append(employee["net_salary"])


total_basic_salaries = sum(basic_salaries)
total_transportation = sum(transportations)
total_deductions = sum(deductions)
total_net_salaries = sum(net_salaries)

average_net_salary = total_net_salaries / len(net_salaries)
highest_net_salary = max(net_salaries)
lowest_net_salary = min(net_salaries)
number_of_employees = len(employees)


print(f"Total net salaries: {total_net_salaries}")
print(f"Average net salary: {average_net_salary}")
print(f"Highest net salary: {highest_net_salary}")
print(f"Lowest net salary: {lowest_net_salary}")
print(f"Number of employees: {number_of_employees}")
print(f"Total basic salaries: {total_basic_salaries}")
print(f"Total transportation: {total_transportation}")
print(f"Total deductions: {total_deductions}")

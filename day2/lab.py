import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ziad",
    database="company"
)

cursor = conn.cursor()


class Employee:
    employees = []

    def __init__(self, first_name, last_name, age, department, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.department = department
        self.salary = salary

        Employee.employees.append(self)

        query = """
        INSERT INTO employee(first_name,last_name,age,department,salary)
        VALUES(%s,%s,%s,%s,%s)
        """
        values = (
            first_name,
            last_name,
            age,
            department,
            salary
        )

        cursor.execute(query, values)
        conn.commit()

        self.id = cursor.lastrowid

    def transfer(self, new_department):
        self.department = new_department

        query = "UPDATE employee SET department=%s WHERE id=%s"
        cursor.execute(query, (new_department, self.id))
        conn.commit()

    def fire(self):
        if self in Employee.employees:
            Employee.employees.remove(self)

        query = "DELETE FROM employee WHERE id=%s"
        cursor.execute(query, (self.id,))
        conn.commit()

    def show(self):
        print("ID:", self.id)
        print("First Name:", self.first_name)
        print("Last Name:", self.last_name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Salary:", self.salary)

    @staticmethod
    def list_employees():
        cursor.execute("SELECT * FROM employee")

        for row in cursor.fetchall():
            print(row)


class Manager(Employee):
    def __init__(
        self,
        first_name,
        last_name,
        age,
        department,
        salary,
        managed_department
    ):
        super().__init__(
            first_name,
            last_name,
            age,
            department,
            salary
        )

        self.managed_department = managed_department

    def show(self):
        print("ID:", self.id)
        print("First Name:", self.first_name)
        print("Last Name:", self.last_name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Salary: Confidential")
        print("Managed Department:", self.managed_department)


employees_map = {}

while True:
    print("\nadd")
    print("list")
    print("show")
    print("transfer")
    print("fire")
    print("q")

    choice = input(">> ")

    if choice == "add":

        emp_type = input("m for manager / e for employee: ")

        first_name = input("First Name: ")
        last_name = input("Last Name: ")
        age = int(input("Age: "))
        department = input("Department: ")
        salary = float(input("Salary: "))

        if emp_type == "m":
            managed_department = input("Managed Department: ")

            emp = Manager(
                first_name,
                last_name,
                age,
                department,
                salary,
                managed_department
            )

        else:
            emp = Employee(
                first_name,
                last_name,
                age,
                department,
                salary
            )

        employees_map[emp.id] = emp

    elif choice == "list":
        Employee.list_employees()

    elif choice == "show":
        emp_id = int(input("Employee ID: "))

        if emp_id in employees_map:
            employees_map[emp_id].show()

    elif choice == "transfer":
        emp_id = int(input("Employee ID: "))
        new_department = input("New Department: ")

        if emp_id in employees_map:
            employees_map[emp_id].transfer(new_department)

    elif choice == "fire":
        emp_id = int(input("Employee ID: "))

        if emp_id in employees_map:
            employees_map[emp_id].fire()
            del employees_map[emp_id]

    elif choice == "q":
        break

conn.close()
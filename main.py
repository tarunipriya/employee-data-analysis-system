from loader import DataLoader
from cleaner import DataCleaner
from analyzer import EmployeeAnalyzer
from report import ReportGenerator


def employee_analysis(analyzer):

    print("\n" + "=" * 60)
    print("EMPLOYEE ANALYSIS")
    print("=" * 60)

    print(f"Total Employees      : {analyzer.get_total_employees()}")
    print(f"Average Salary       : ₹{analyzer.get_average_salary()}")
    print(f"Highest Salary       : ₹{analyzer.get_highest_salary()}")
    print(f"Lowest Salary        : ₹{analyzer.get_lowest_salary()}")
    print(f"Average Age          : {analyzer.get_average_age()} Years")
    print(f"Average Experience   : {analyzer.get_average_experience()} Years")


def department_analysis(analyzer):

    print("\n" + "=" * 60)
    print("DEPARTMENT ANALYSIS")
    print("=" * 60)

    print("\nEmployees by Department")
    print("-" * 60)
    print(analyzer.employees_by_department())

    print("\nAverage Salary by Department")
    print("-" * 60)
    print(analyzer.average_salary_by_department())

    print("\nHighest Salary by Department")
    print("-" * 60)
    print(analyzer.highest_salary_by_department())

    print("\nLowest Salary by Department")
    print("-" * 60)
    print(analyzer.lowest_salary_by_department())


def search_employee(analyzer):

    print("\nSearch By")

    print("1. Name")
    print("2. Department")
    print("3. City")

    choice = input("Enter choice : ")

    if choice == "1":

        name = input("Enter Employee Name : ")

        print(analyzer.search_by_name(name))

    elif choice == "2":

        dept = input("Enter Department : ")

        print(analyzer.search_by_department(dept))

    elif choice == "3":

        city = input("Enter City : ")

        print(analyzer.search_by_city(city))

    else:

        print("Invalid Choice")


def main():

    loader = DataLoader("../data/employees.csv")

    df = loader.load_data()

    if df is None:
        return

    while True:

        print("\n" + "=" * 60)
        print("EMPLOYEE DATA ANALYSIS SYSTEM")
        print("=" * 60)

        print("1. Dataset Summary")
        print("2. Clean Dataset")
        print("3. Employee Analysis")
        print("4. Department Analysis")
        print("5. Search Employee")
        print("6. Export Cleaned Dataset")
        print("7. Exit")

        choice = input("\nEnter your choice : ")

        if choice == "1":

            loader.show_summary(df)

        elif choice == "2":

            cleaner = DataCleaner(df)

            df = cleaner.clean_dataset()

        elif choice == "3":

            analyzer = EmployeeAnalyzer(df)

            employee_analysis(analyzer)

        elif choice == "4":

            analyzer = EmployeeAnalyzer(df)

            department_analysis(analyzer)

        elif choice == "5":

            analyzer = EmployeeAnalyzer(df)

            search_employee(analyzer)

        elif choice == "6":

            report = ReportGenerator(df)

            report.export_cleaned_dataset()

        elif choice == "7":

            print("\nThank You!")

            break

        else:

            print("\nInvalid Choice")


if __name__ == "__main__":
    main()
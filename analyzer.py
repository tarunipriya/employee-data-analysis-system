import numpy as np


class EmployeeAnalyzer:
    """
    Performs employee and department analysis.
    """

    def __init__(self, df):
        self.df = df

    # ======================================================
    # EMPLOYEE ANALYSIS
    # ======================================================

    def get_total_employees(self):
        return self.df.shape[0]

    def get_average_salary(self):
        return round(np.mean(self.df["Salary"]), 2)

    def get_highest_salary(self):
        return np.max(self.df["Salary"])

    def get_lowest_salary(self):
        return np.min(self.df["Salary"])

    def get_average_age(self):
        return round(np.mean(self.df["Age"]), 2)

    def get_average_experience(self):
        return round(np.mean(self.df["Experience"]), 2)

    # ======================================================
    # DEPARTMENT ANALYSIS
    # ======================================================

    def employees_by_department(self):
        return self.df["Department"].value_counts()

    def average_salary_by_department(self):
        return self.df.groupby("Department")["Salary"].mean().round(2)

    def highest_salary_by_department(self):
        return self.df.groupby("Department")["Salary"].max()

    def lowest_salary_by_department(self):
        return self.df.groupby("Department")["Salary"].min()

    # ======================================================
    # SEARCH EMPLOYEE
    # ======================================================

    def search_by_name(self, name):

        result = self.df[
            self.df["Name"].str.lower() == name.lower()
        ]

        return result

    def search_by_department(self, department):

        result = self.df[
            self.df["Department"].str.lower() == department.lower()
        ]

        return result

    def search_by_city(self, city):

        result = self.df[
            self.df["City"].str.lower() == city.lower()
        ]

        return result
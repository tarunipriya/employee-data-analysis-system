import pandas as pd


class DataCleaner:
    """
    Handles cleaning operations on the employee dataset.
    """

    def __init__(self, df):
        self.df = df

    def show_missing_values(self):
        print("\n" + "=" * 60)
        print("MISSING VALUES")
        print("=" * 60)
        print(self.df.isnull().sum())

    def remove_duplicates(self):

        before = self.df.shape[0]

        self.df = self.df.drop_duplicates()

        after = self.df.shape[0]

        print(f"\n✅ Duplicate Rows Removed : {before-after}")

    def fill_missing_values(self):

        if "Age" in self.df.columns:
            self.df["Age"] = self.df["Age"].fillna(self.df["Age"].mean())

        if "Salary" in self.df.columns:
            self.df["Salary"] = self.df["Salary"].fillna(self.df["Salary"].mean())

        if "Experience" in self.df.columns:
            self.df["Experience"] = self.df["Experience"].fillna(
                self.df["Experience"].mean()
            )

        if "City" in self.df.columns:
            self.df["City"] = self.df["City"].fillna("Unknown")

        if "Performance" in self.df.columns:
            self.df["Performance"] = self.df["Performance"].fillna("Average")

        print("✅ Missing Values Filled Successfully")

    def rename_columns(self):

        self.df.columns = self.df.columns.str.strip()

        print("✅ Column Names Standardized")

    def change_data_types(self):

        self.df["Age"] = self.df["Age"].astype(int)
        self.df["Salary"] = self.df["Salary"].astype(int)
        self.df["Experience"] = self.df["Experience"].astype(int)

        print("✅ Data Types Updated Successfully")

    def clean_dataset(self):

        print("\nCleaning Dataset...\n")

        self.show_missing_values()

        self.remove_duplicates()

        self.fill_missing_values()

        self.rename_columns()

        self.change_data_types()

        print("\n✅ Dataset Cleaning Completed Successfully!")

        return self.dfdone
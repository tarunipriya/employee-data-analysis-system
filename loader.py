import pandas as pd


class DataLoader:
    """
    Handles loading and displaying information
    about the employee dataset.
    """

    def __init__(self, file_path):
        self.file_path = file_path

    def load_data(self):
        """
        Load CSV file.
        """

        try:

            df = pd.read_csv(self.file_path)

            print("\n✅ Dataset Loaded Successfully!\n")

            return df

        except FileNotFoundError:

            print("\n❌ File Not Found!")

            return None

        except Exception as e:

            print(f"\n❌ Error : {e}")

            return None

    def show_summary(self, df):

        print("\n" + "=" * 60)
        print("            EMPLOYEE DATASET SUMMARY")
        print("=" * 60)

        print(f"\nTotal Rows      : {df.shape[0]}")
        print(f"Total Columns   : {df.shape[1]}")

        print("\nColumns")
        print("-" * 60)

        for column in df.columns:
            print(column)

        print("\nData Types")
        print("-" * 60)
        print(df.dtypes)

        print("\nMissing Values")
        print("-" * 60)
        print(df.isnull().sum())

        print("\nDuplicate Rows")
        print("-" * 60)
        print(df.duplicated().sum())

        print("\nMemory Usage")
        print("-" * 60)
        print(df.memory_usage(deep=True))

        print("\nFirst Five Rows")
        print("-" * 60)
        print(df.head())

        print("\nLast Five Rows")
        print("-" * 60)
        print(df.tail())

        print("\nStatistical Summary")
        print("-" * 60)
        print(df.describe(include="all"))

        print("=" * 60)
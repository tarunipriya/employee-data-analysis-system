import os


class ReportGenerator:
    """
    Generates and exports reports.
    """

    def __init__(self, df):
        self.df = df

    def export_cleaned_dataset(self):

        # Create reports folder if it doesn't exist
        os.makedirs("../reports", exist_ok=True)

        output_path = "../reports/cleaned_employees.csv"

        self.df.to_csv(output_path, index=False)

        print("\n" + "=" * 60)
        print("REPORT GENERATED")
        print("=" * 60)
        print(f"✅ Cleaned dataset exported successfully!")
        print(f"📁 Location : {output_path}")
        print("=" * 60)
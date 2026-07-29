import pandas as pd


class DataLoader:
    """
    Loads and preprocesses the sales dataset.
    """

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_data(self):
        """
        Read the CSV file.
        """
        self.df = pd.read_csv(self.file_path)
        return self.df

    def preprocess_data(self):
        """
        Clean and preprocess the dataset.
        """

        if self.df is None:
            raise ValueError("Dataset not loaded!")

        # Convert date columns
        self.df["Order Date"] = pd.to_datetime(
            self.df["Order Date"],
            dayfirst=True
        )

        self.df["Ship Date"] = pd.to_datetime(
            self.df["Ship Date"],
            dayfirst=True
        )

        # Fill missing Postal Codes
        self.df["Postal Code"] = self.df["Postal Code"].fillna(0)

        # Remove duplicate rows
        self.df.drop_duplicates(inplace=True)

        # Create new date features
        self.df["Year"] = self.df["Order Date"].dt.year
        self.df["Month"] = self.df["Order Date"].dt.month
        self.df["Month Name"] = self.df["Order Date"].dt.month_name()
        self.df["Quarter"] = self.df["Order Date"].dt.quarter

        return self.df

    def get_dataframe(self):
        """
        Return the cleaned DataFrame.
        """
        return self.df
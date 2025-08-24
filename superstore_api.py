"""
Filename: superstore_api.py
Author: Mahitha Gudipaty and Bavishya Bachu

Description:
Loads and prepares the Superstore dataset for interactive filtering.
Provides helper functions for retrieving regions, categories, sub-categories,
date ranges, and filtered data based on widget inputs.

Output:
A class that returns filtered DataFrame and metadata for widget options.
"""

import pandas as pd

class SuperstoreAPI:
    """
    Class to manage and interact with the Superstore dataset.
    Includes methods to access cleaned data, filter by user inputs,
    and get values for dashboard widget menus.
    """

    def __init__(self, csv_path="Sample - Superstore.csv"):
        """
        Loads and preprocesses the Superstore dataset from a CSV file.
        Cleans column names and adds derived date-based columns for filtering.

        Parameters:
            csv_path (str): The file path to the Superstore CSV dataset.

        Returns:
            None
        """
        self.df = pd.read_csv(csv_path, encoding="ISO-8859-1", parse_dates=["Order Date", "Ship Date"])

        # Clean column names for easier access
        self.df.columns = [col.strip().replace(" ", "_") for col in self.df.columns]

        # Add useful date-related columns
        self.df["Order_Year"] = self.df["Order_Date"].dt.year
        self.df["Order_Month"] = self.df["Order_Date"].dt.to_period("M")

    def get_data(self):
        """
        Retrieves the full, cleaned dataset with additional columns for analysis.

        Parameters:
            None

        Returns:
            pandas.DataFrame: The full Superstore dataset after preprocessing.
        """
        return self.df

    def get_regions(self):
        """
        Retrieves a list of all unique region names in the dataset.

        Parameters:
            None

        Returns:
            list: A sorted list of unique region values (e.g., 'West', 'East').
        """
        return sorted(self.df["Region"].dropna().unique())

    def get_categories(self):
        """
        Retrieves a list of all unique product categories in the dataset.

        Parameters:
            None

        Returns:
            list: A sorted list of unique category names (e.g., 'Furniture', 'Technology').
        """
        return sorted(self.df["Category"].dropna().unique())

    def get_subcategories(self, category=None):
        """
        Retrieves a list of unique sub-categories.
        If a category is provided, returns only sub-categories within that category.

        Parameters:
            category (str, optional): A product category to filter sub-categories by.
                                      If None, all sub-categories are returned.

        Returns:
            list: A sorted list of sub-categories as strings.
        """
        if category:
            return sorted(self.df[self.df["Category"] == category]["Sub-Category"].unique())
        return sorted(self.df["Sub-Category"].unique())

    def get_date_range(self):
        """
        Determines the earliest and latest order dates in the dataset.
        Useful for setting the range of the DateRangeSlider widget.

        Parameters:
            None

        Returns:
            tuple: A tuple containing two pandas.Timestamp objects representing
               the minimum and maximum Order_Date.
        """
        return self.df["Order_Date"].min(), self.df["Order_Date"].max()

    def filter_data(self, region=None, category=None, subcategory=None, date_range=None):
        """
        Applies filters to the dataset based on selected regions, categories, sub-categories,
        and a date range.

        Parameters:
            region (list, optional): List of region names to filter by.
            category (list, optional): List of category names to filter by.
            subcategory (list, optional): List of sub-category names to filter by.
            date_range (tuple, optional): Tuple of (start_date, end_date) to filter the order dates.

        Returns:
            pandas.DataFrame: A new DataFrame containing only the rows that match all filters.
        """
        df = self.df.copy()  # Make a copy of the dataset to avoid modifying the original

        # If user selected specific regions, filter the dataset to include only those regions
        if region:
            df = df[df["Region"].isin(region)]

        # If categories were selected, filter the dataset by those categories
        if category:
            df = df[df["Category"].isin(category)]

        # If sub-categories were selected, apply that filter too
        if subcategory:
            df = df[df["Sub-Category"].isin(subcategory)]

        # If a date range is selected, convert it to datetime and filter rows within that range
        if date_range:
            start = pd.to_datetime(date_range[0])  # Convert start date
            end = pd.to_datetime(date_range[1])  # Convert end date
            df = df[(df["Order_Date"] >= start) & (df["Order_Date"] <= end)]

        return df  # Return the filtered dataset to be used in the dashboard

def main():
    """
    Demonstrates the usage of the SuperstoreAPI class for basic testing.
    Loads the dataset, prints metadata for widgets, and applies a sample filter.
    """
    # Instantiate the API with the dataset
    api = SuperstoreAPI("Sample - Superstore.csv")

    # Print sample metadata
    print("Available Regions:", api.get_regions())
    print("Available Categories:", api.get_categories())
    print("Available Sub-Categories:", api.get_subcategories())
    print("Date Range:", api.get_date_range())

    # Apply a sample filter (e.g., only West region and Technology category)
    filtered_df = api.filter_data(
        region=["West"],
        category=["Technology"],
        subcategory=[],
        date_range=api.get_date_range()
    )

    # Show the number of filtered rows and preview the data
    print(f"\nFiltered Rows: {len(filtered_df)}")
    print(filtered_df.head())


# Run the main function if this file is executed directly
if __name__ == "__main__":
    main()

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class RetailAnalyzer:
    def __init__(self):
        self.data = None  # dataset will be stored here

    # 1. Load Data
    def load_data(self, file_path):
        """
        Loads CSV file into a DataFrame.
        """
        try:
            self.data = pd.read_csv(file_path)

            # Convert Date column into datetime format (important for plotting trends)
            if "Date" in self.data.columns:
                self.data["Date"] = pd.to_datetime(self.data["Date"], errors="coerce")

            print("\n Data loaded successfully!\n")
            print(self.data)  # show only first 5 rows
        except Exception as e:
            print(f" Error loading data: {e}")

    # 2. Calculate Metrics
    def calculate_metrics(self):
        """
        Prints basic sales metrics: total, average, and number of transactions.
        """
        if self.data is None:
            print(" Please load data first!")
            return
        
        total_sales = self.data["Total Amount"].sum()
        avg_sales = self.data["Total Amount"].mean()
        num_transactions = self.data["Transaction ID"].nunique()
        
        print("\n===== Sales Metrics =====")
        print(f" Total Sales: {total_sales}")
        print(f" Average Sale: {avg_sales:.2f}")
        print(f" Number of Transactions: {num_transactions}")

    # 3. Filter Data
    def filter_data(self, category):
        """
        Filters dataset by product category.
        """
        if self.data is None:
            print(" Please load data first!")
            return
        filtered = self.data[self.data["Product Category"] == category]
        if filtered.empty:
            print(f" No data found for category: {category}")
        else:
            print(f"\nFiltered Data for Category: {category}")
            print(filtered)

    # 4. Display Summary
    def display_summary(self):
        """
        Shows summary statistics of the dataset.
        """
        if self.data is None:
            print(" Please load data first!")
            return
        print("\n===== Dataset Summary =====")
        print(self.data.describe(include="all"))

    # 5. Visualize Data
    def visualize_data(self):
        """
        Provides a submenu for different types of visualizations.
        """
        if self.data is None:
            print(" Please load data first!")
            return

        while True:
            print("\n===== Visualization Menu =====")
            print("1. Bar Plot - Sales by Category")
            print("2. Line Plot - Sales Over Time")
            print("3. Correlation Heatmap")
            print("4. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    plt.figure(figsize=(10, 6))
                    sales_by_category = self.data.groupby("Product Category")["Total Amount"].sum()
                    sales_by_category.plot(kind="bar", color="skyblue",rot=45)
                    plt.title("Total Sales by Category")
                    plt.xlabel("Product Category")
                    plt.ylabel("Total Sales")
                    plt.show()

                elif choice == "2":
                    if "Date" not in self.data.columns:
                        print(" 'Date' column not available for plotting sales trend.")
                        continue
                    plt.figure(figsize=(12, 6))
                    sales_trend = self.data.groupby("Date")["Total Amount"].sum()
                    sales_trend.plot(kind="line", marker="o", color="green",rot=45)
                    plt.title("Sales Trend Over Time")
                    plt.xlabel("Date")
                    plt.ylabel("Total Sales")
                    plt.show()

                elif choice == "3":
                    plt.figure(figsize=(8, 6))
                    numeric_data = self.data.select_dtypes(include=["number"])
                    sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm")
                    plt.title("Correlation Heatmap")
                    plt.show()

                elif choice == "4":
                    break
                else:
                    print(" Invalid choice. Please enter 1–4.")

            except Exception as e:
                print(f" Failed to visualize data: {e}")

# ===== Main Menu =====

analyzer = RetailAnalyzer()

while True:
    print("\n====== Retail Sales Data Analyzer ======")
    print("1. Load Data")
    print("2. Calculate Metrics")
    print("3. Filter Data")
    print("4. Display Summary")
    print("5. Visualize Data")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        path = input("Enter CSV file path : ")
        analyzer.load_data(path)
        
    elif choice == "2":
        analyzer.calculate_metrics()
        
    elif choice == "3":
        cat = input("Enter Product Category to filter: ")
        analyzer.filter_data(cat)
        
    elif choice == "4":
        analyzer.display_summary()
        
    elif choice == "5":
        analyzer.visualize_data()
        
    elif choice == "6":
        print(" Exiting program. Goodbye!")
        break
    
    else:
        print(" Invalid choice. Please try again.")

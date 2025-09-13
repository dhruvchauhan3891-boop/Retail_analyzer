

Retail Sales Data Analyzer
Project Description
This is a Python-based interactive tool for analyzing and visualizing retail sales data from a CSV file. The program is built around a RetailAnalyzer class that encapsulates all the core functionalities, making the code modular and easy to manage.

The tool provides a menu-driven interface, allowing users to:

Load and validate a dataset.

Calculate key sales metrics.

Filter data by specific categories.

View a summary of the dataset.

Generate various visualizations like bar plots, line plots, and heatmaps.

Features
Interactive Menu: A command-line interface guides the user through different analysis options.

Data Loading: Safely loads data from a specified CSV file using pandas.

Metrics Calculation: Computes essential metrics such as total sales, average sale amount, and total number of transactions.

Data Filtering: Allows for quick filtering of the dataset based on Product Category.

Comprehensive Summary: Provides a quick overview of the dataset's statistical properties.

Data Visualization: Generates informative plots to visually represent sales trends and relationships, using matplotlib and seaborn.

Requirements
To run this application, you need to have Python installed along with the following libraries. You can install them by running this command in your terminal:

Bash

pip install pandas matplotlib seaborn
How to Use
Save the Code: Save the Python code you provided into a file named retail_analyzer.py.

Prepare the Data: Make sure you have a CSV file with your sales data. The program expects the following columns to be present:

Date

Transaction ID

Product Category

Total Amount

Run the Program: Open your terminal or command prompt, navigate to the directory where you saved your files, and run the script:

Bash

python retail_analyzer.py
Follow the Prompts: The program will present you with a main menu. Enter your choice (1-6) to perform different operations. For example, enter 1 to load your CSV file and then proceed with other analysis options.
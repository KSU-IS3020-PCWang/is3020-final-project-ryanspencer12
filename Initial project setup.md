# IS 3020 Final Project

## Student and Project Information

- Student name: Ryan Spencer
- GitHub username: ryanspencer12
- Project title: Dance Studio Rehearsal & Costume Inventory Tracker
- Application purpose: Efficient organization of costumes

## How to Run the Application

Standard Python 3, Python application script containing the inventory functions and main menu loop
Steps to Run in PyCharm:
Open the project folder in PyCharm and make sure studio_inventory.csv (if you already have starter data) is placed in the working directory for the project.
Open the main Python script file in the editor.
Run the script using PyCharm's Run button
Interact with the numbered menu (1–7) in the PyCharm Run/console pane, using option 6 or 7 to save changes to studio_inventory.csv.

## Major Features

The Dance Studio Rehearsal & Costume Inventory Tracker replaces unorganized systems like paper clipboards and scattered notes with a structured, menu-driven Python program. By centralizing inventory records in a CSV file and automating updates, directors save hours of administrative work and gain immediate visibility into stock availability. The project maintains a realistic, appropriate scope for IS 3020 by relying strictly on foundational Python concepts, such as CSV and text file handling, lists of dictionaries, loops, conditionals, and custom functions, without requiring complex databases or external web frameworks.

## Python Concepts Used

Python Concepts Used
Functions (def): Breaks tasks into focused helper functions (load_inventory, save_inventory, display_inventory, add_inventory_item, update_checkout_status, find_low_inventory, and write_summary_report) using parameters and return values.
Collections (Lists and Dictionaries): Holds runtime records in a list (inventory) where each entry is a dictionary with keys "item", "category", "quantity", "checked_out", and "reorder_level", plus temporary lists like low_items.
Conditionals (if, elif, else): Routes menu choices, checks "checkout" vs. "return", verifies available stock or checked-out counts before changing numbers, flags quantity < reorder_level, and reports when an item is not found.
Loops (while and for): Uses a while loop to keep the menu active until choice "7", and for loops to read CSV lines, print or update item dictionaries, count totals, and write output files.
File Persistence: Reads studio_inventory.csv with with open(file_name, "r"), skips the header with .readline(), parses fields with .strip().split(","), converts numbers with int(), saves CSV rows in "w" mode, and writes studio_summary.txt in "w" mode.
Exception Handling (try/except): Catches FileNotFoundError in load_inventory() if the CSV file is missing, and catches ValueError when converting user input() strings into integers for quantities or check-out amounts.

## Data Files

Data Files
studio_inventory.csv (CSV File): Stores the persistent costume and supply inventory with a header row and comma-separated fields:
item (str): Name of the costume piece or supply.
category (str): Category or style label for the item.
quantity (int): Number of units currently available in stock.
checked_out (int): Number of units currently checked out.
reorder_level (int): Minimum stock threshold before triggering a low-inventory alert.

## Testing Summary

Normal Workflow: Loaded studio_inventory.csv, displayed items, added a new item, ran a "checkout" and a "return", checked low inventory, wrote studio_summary.txt, and saved back to studio_inventory.csv.
Invalid Numeric Input (ValueError): Tested entering non-integer text when adding items or entering a check-out/return amount, confirming the program prints a friendly message instead of crashing.
Stock and Action Edge Cases: Tested checking out more than quantity in stock, returning more than checked_out, entering an unknown item name (found = False), and entering an invalid menu choice.
Missing File (FileNotFoundError): Tested running with a missing studio_inventory.csv file, confirming load_inventory() prints "File not found." and returns an empty list cleanly.

## AI Use

Summary of AI-Assisted Improvements (AI_USAGE.md): Used AI to refine and organize the application using only the basic Python concepts and coding style from lab work (lists of dictionaries, with open(...), .readline(), .strip().split(","), try/except FileNotFoundError and ValueError, and while/for loops). Key improvements included keeping a consistent 5-key dictionary schema across all functions, adding stock and return checks plus a found check during updates, and keeping each helper function focused and easy to follow.

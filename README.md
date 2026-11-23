# IS 3020 Final Project

## Student and Project Information

- Student name: Ryan Spencer
- GitHub username: ryanspencer12
- Project title: Dance Studio Rehearsal & Costume Inventory Tracker
- Application purpose: Efficient organization of costumes

## How to Run the Application

Explain the required Python version, required files, and the exact steps for starting the application in PyCharm.

## Major Features

List the major user-facing features implemented in the final application.
The Dance Studio Rehearsal & Costume Inventory Tracker replaces unorganised
systems like paper clipboards with a structured, menu-driven Python program. By
centralizing inventory records in a CSV file and automating updates, directors save
hours of administrative work and gain immediate visibility into stock availability. The
project maintains a realistic, appropriate scope for IS 3020 by relying strictly on
foundational Python concepts, such as CSV and text file handling, lists of
dictionaries, loops, conditionals, and custom functions, without requiring complex
databases or external web frameworks
## Python Concepts Used

Explain how the application uses functions, collections, conditionals, loops, file persistence, and exception handling.
. Python Concepts and Data Plan
• Supporting Python Concepts: Uses basic data types (str, int, float), lists of
dictionaries for structured records, conditionals (if/elif/else) for menu routing and
stock checks, loops (while/for) for menu execution and file iteration, modular
functions (def with parameters and return), input() with type conversion,
and try/except blocks to handle FileNotFoundError and ValueError safely.
• Data Organization: Each record stores five labeled
fields: item (str), category (str), quantity (int), checked_out (int),
and reorder_level (int). During execution, records are held in memory as a list of
dictionaries.
• File Persistence: Structured inventory records are loaded from and saved to a
comma-separated CSV file (studio_inventory.csv) using .readline() and .split(","),
while generated production summaries are exported as a plain text file
(studio_summary.txt) using write mode ("w").

## Data Files

Describe each CSV or JSON file and provide a brief explanation of its fields.
The program is organized into modular functions using snake_case naming conventions:
• Core Functions (Required for Version 1):
1. load_inventory(file_name): Reads CSV records into a list of dictionaries
with error handling.
2. save_inventory(file_name, inventory): Persists updated inventory counts
back to the CSV file.
3. display_inventory(inventory): Prints all current stock, categories, and
check-out details in a readable format.
4. add_inventory_item(inventory): Prompts the user for new item details and
validates numeric inputs.
5. update_checkout_status(inventory): Manages garment check-outs and
returns while checking available stock.
6. find_low_inventory(inventory): Filters and displays items falling below their
reorder thresholds.
7. write_summary_report(file_name, inventory): Exports production totals
and low-stock alerts to a text file.
• Optional Enhancements: Category filtering (search_by_category) and studio
readiness percentage calculations (calculate_studio_readiness

## Testing Summary

Describe the major scenarios tested, including invalid input and file-related errors.

## AI Use

Complete `AI_USAGE.md` and summarize the most important AI-assisted improvements here.

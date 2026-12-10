# AI Improvement Record

## Original Development

Explain how you developed the original version and describe any AI assistance used before the first required commit. AI use during this stage should be minimal.
I built the initial version of the Dance Studio Rehearsal & Costume Inventory Tracker myself using the foundational Python techniques covered in IS 3020, such as functions, loops, conditionals, lists of dictionaries, input(), try/except blocks, and CSV/text file read-and-write operations. Before the first commit, I kept AI assistance minimal and relied heavily my own lab work and proposal structure to set up the core functions.
## AI Tools Used

List each AI tool used while improving the application.
I used Gemini during refinement to debug, review logic,and generate a clean baseline version of the script
## Improvements Requested

Describe the important prompts or requests you gave the AI. Do not paste a complete chat transcript.
I focused on keeping the implementation straightforward by using lists of dictionaries and loops without adding external libraries or complex structures.
## Changes Accepted

For each major accepted change, explain what changed, why you accepted it, and how you verified that you understood it.
Consistent Dictionary Schema Across Functions: Standardized each inventory record around five keys (item, category, quantity, checked_out, and reorder_level) so loading, displaying, updating, low-stock checks, and saving all read and write the exact same fields. I accepted this because it prevents key mismatches across functions, and I verified it by tracing how each function accesses dictionary keys in order.
Stock and Return Validation in Checkout Updates: Added checks comparing the requested amount against quantity on checkouts and against checked_out on returns, along with a found flag when an item name does not match. I accepted this because it stops counts from going negative, and I verified it by walking through checkout, return, and missing-item cases line by line.
Input Validation and File Error Handling: Kept try/except ValueError around numeric input() conversions and try/except FileNotFoundError around loading the CSV file. I accepted this because bad typed numbers or a missing starter CSV would otherwise crash the program, and I verified it by checking what happens when non-integers are entered or the file is absent.
## Changes Rejected or Revised
Describe any AI suggestion you rejected or modified and explain why.
Avoided Advanced Libraries or Heavy OOP: I Kept any AI suggestions strictly limited to basic standard Python patterns, with things we learned inn class. Rather than introducing classes, external modules, or complex data structures, since the assignment requires staying within IS 3020 techniques and student-level readability.


## What I Learned

Explain what you learned by reviewing and applying the AI-assisted improvements.
Refining the tracker with AI helped me see how small consistency details, like matching dictionary keys across every function, validating user numbers before doing math, and separating file reading/writing into dedicated helpers—keep a student script clean and bug-free. Because I wrote the core logic and structure myself first, using AI to polish edge cases made it easier to spot potential errors early and stay confident in every line of code I submit. I leaned that AI is a great tool, but it should only be used to assist.

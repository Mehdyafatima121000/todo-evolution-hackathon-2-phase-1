import sys
import os
# Add the project root to the path so we can import main
sys.path.insert(0, os.path.abspath('.'))

import main

# Adding some sample tasks for testing
main.add_task("Buy groceries", "Milk, bread, eggs")
main.add_task("Walk the dog", "In the park")
main.add_task("Finish report", "Due by end of week")

print("Tasks added. You can now test toggling with:")
print("python main.py complete 1")
print("python main.py toggle 1")
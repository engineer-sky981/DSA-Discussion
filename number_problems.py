import os
import re

files = [
    "01-Linear-Data-Structures.md",
    "02-Non-Linear-Data-Structures.md",
    "03-Algorithms-And-Patterns.md",
    "04-Advanced-Coding-Patterns.md",
    "05-Dynamic-Programming-Mastery.md"
]

base_dir = r"C:\Users\sumit\Desktop\Engineer-SKY\DSA-Discussion\FAANG-DSA-Roadmap"
global_counter = 1

for file_name in files:
    file_path = os.path.join(base_dir, file_name)
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        continue
        
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    new_lines = []
    for line in lines:
        # Match table rows that contain problem entries
        # Look for | **Easy** | Problem Name |
        if re.match(r"^\|\s*\*\*.*\*\*\s*\|", line):
            parts = line.split("|")
            if len(parts) >= 4:
                # Add the number to the problem name
                problem_name = parts[2].strip()
                # Check if it already has a number to avoid double numbering
                if not re.match(r"^\d+\.", problem_name):
                    parts[2] = f" {global_counter}. {problem_name} "
                    global_counter += 1
                line = "|".join(parts)
        new_lines.append(line)
        
    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(new_lines)

print(f"Successfully added serial numbers up to {global_counter - 1} across all files.")

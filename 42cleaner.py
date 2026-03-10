#!/usr/bin/env python3

import os
from pathlib import Path

def check_lines(content):
	corrected_content = []
	is_incomment = False
	count_line = 0

	for line in content:
		count_line = count_line + 1
		if line.startswith("/*") or line.__contains__("/*"):
			is_incomment = True
		if not line.__contains__("// printf"):
			if line.__contains__("printf") and not is_incomment:
				line = line.replace("printf", "// printf")
				print(f"\033[33mreplaced a printf in line {count_line}/{len(content)}\33[0m")
		
		if line.endswith("*/") or line.__contains__("*/"):
			is_incomment = False
		corrected_content.append(line)
	return corrected_content

def process_file(file, current_directory):
	with open(f"{current_directory._str}/{file}", "r") as f:
		content = f.readlines()
	content = check_lines(content)
	with open(f"{current_directory._str}/{file}", "w") as f:
		for line in content:
			f.write(line)
	
def	main():
	current_directory = Path.cwd()
	for file in current_directory.iterdir():
		if file.is_file() and file.name.endswith(".c"):	
			print(f"\033[92mprocessing file: {file.name}\033[0m")
			process_file(file.name, current_directory)

if __name__ == "__main__":
	main()
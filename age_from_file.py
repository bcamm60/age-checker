import argparse
from datetime import date

def calculate_age(birth_year):
	return date.today().year - birth_year
	
def describe_person(name, birth_year):
	age = calculate_age(birth_year)
	status = "adult" if age >= 18 else "minor"
	return f"{name} is {age} years old ({status})"
	
def parse_line(line):
	"""
	Parses a single line of input.
	Returns (name, birth_year) or raises ValueError.
	"""
	line = line.strip()
	
	if not line:
		raise ValueError("empty line")
	
	parts = line.split(",")
	
	if len(parts) != 2:
		raise ValueError("invalid format")
		
	name, year_text = parts
	
	try:
		birth_year = int(year_text)
	except ValueError:
		raise ValueError("invalid birth year")
	
	return name, birth_year
	
def process_file(input_file, output_file):
	processed = 0
	success = 0
	errors = 0
	
	with open(input_file, "r") as infile, open(output_file, "w") as outfile:
		for line_number, line in enumerate(infile, start=1):
			processed += 1
			
			try:
				name, birth_year = parse_line(line)
				result = describe_person(name, birth_year)
				outfile.write(result + "\n")
				success += 1
			
			except ValueError as e:
				outfile.write(f"Line {line_number}: {e}\n")
				errors += 1
	
	print("Processing complete.")
	print(f"Processed: {processed}")
	print(f"Successful: {success}")
	print(f"Errors: {errors}")
	
def main():
	parser = argparse.ArgumentParser(
		description="Process a file of names and birth years."
	)
	
	parser.add_argument(
		"input_file",
		help="Input file containing name,birth_year lines"
	)
	
	parser.add_argument(
		"output_file",
		help="File to write results to"
	)
	
	args = parser.parse_args()
	
	
	process_file(args.input_file, args.output_file)
	
if __name__ == "__main__":
	main()
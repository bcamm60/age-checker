import pytest
from age_from_file import parse_line, calculate_age, describe_person, process_file

def test_parse_line_valid():
	name, year = parse_line("Brandon,1987")
	assert name == "Brandon"
	assert year == 1987

def test_parse_line_empty():
	with pytest.raises(ValueError):
		parse_line("")

def test_parse_line_invalid_format():
	with pytest.raises(ValueError):
		parse_line("Brandon")
	
def test_parse_line_invalid_year():
	with pytest.raises(ValueError):
		parse_line("Brandon,abc")
		
from datetime import date

def test_calculate_age():
	current_year = date.today().year
	assert calculate_age(current_year - 20) == 20
	
def test_describe_person_adult():
	result = describe_person("Alex", 1990)
	assert "Alex" in result
	assert "adult" in result
	
def test_describe_person_minor():
	result = describe_person("Jamie", date.today().year - 10)
	assert "minor" in result
	
def test_process_file_end_to_end(tmp_path):
	# Create temp input file
	input_file = tmp_path / "input.txt"
	input_file.write_text(
		"Brandon,1987\n"
		"Alex,abc\n"
		"\n"
		"Jamie,2015\n"
	)
	
	# Define temp output file
	output_file = tmp_path / "output.txt"
	
	# Run the function
	process_file(input_file, output_file)
	
	# Read output
	output_text = output_file.read_text()
	
	# Assertions
	assert "Brandon is" in output_text
	assert "invalid birth year" in output_text
	assert "empty line" in output_text
	assert "Jamie is" in output_text
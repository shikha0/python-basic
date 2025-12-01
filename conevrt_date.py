#13write a program to convert date from yyyy-mm-dd format to dd-mm-yyyy format.

def convert_date(date_string):
    year, month, day = date_string.split('-')
    return f"{day}-{month}-{year}"

input_date = "2025-03-15"
converted_date = convert_date(input_date)
print("Converted Date:", converted_date)
from pathlib import Path

script_folder = Path(__file__).parent

file_location = script_folder / 'notes.txt'

print(file_location)

if file_location.exists():
    print("file exists")
else:
    print("file doesnt exist")

# file_location.is_file()

JSON_location = script_folder / 'students.json'

print(JSON_location)

if JSON_location.exists():
    print("file exists")
else:
    print("file doesnt exist")
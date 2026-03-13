from functions.get_file_content import get_file_content

print("Checking Lorem.txt content")
content = get_file_content("calculator", "lorem.txt")
print(f"length: {len(content)}")

print("Getting main.py content:")
print(get_file_content("calculator", "main.py"))
print("Getting main.py content:")
print(get_file_content("calculator", "pkg/calculator.py"))
print("Getting main.py content:")
print(get_file_content("calculator", "/bin/cat"))
print("Getting main.py content:")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
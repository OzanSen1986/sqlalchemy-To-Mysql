from datetime import datetime, UTC

prompt = datetime.strptime(input('Enter data in iso-format (YYYY-MM-DD): '), '%Y-%m-%d')

print(prompt)
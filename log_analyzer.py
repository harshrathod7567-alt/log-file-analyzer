def read_log_file(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    return lines

logs = read_log_file('sample.log')
for line in logs:
    print(line.strip())

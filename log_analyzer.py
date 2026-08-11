def read_log_file(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    return lines

def find_failed_logins(lines):
    failed_attempts = {}  # ip -> count of failures
    
    for line in lines:
        if "LOGIN FAILED" in line:
            # extract the ip= part from the line
            parts = line.split("ip=")
            if len(parts) > 1:
                ip = parts[1].strip()
                failed_attempts[ip] = failed_attempts.get(ip, 0) + 1
    
    return failed_attempts

logs = read_log_file('sample.log')
failed = find_failed_logins(logs)

print("Failed login attempts by IP:")
for ip, count in failed.items():
    print(f"{ip}: {count} failed attempts")
    if count >= 3:
        print(f"  ⚠️ WARNING: Possible brute-force attack from {ip}")

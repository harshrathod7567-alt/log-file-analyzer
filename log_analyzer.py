def read_log_file(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    return lines

def find_failed_logins(lines):
    failed_attempts = {}
    
    for line in lines:
        if "LOGIN FAILED" in line:
            parts = line.split("ip=")
            if len(parts) > 1:
                ip = parts[1].strip()
                failed_attempts[ip] = failed_attempts.get(ip, 0) + 1
    
    return failed_attempts

def write_report(failed_attempts, output_file="report.txt"):
    with open(output_file, 'w') as f:
        f.write("=== Log Analysis Report ===\n\n")
        f.write("Failed login attempts by IP:\n")
        for ip, count in failed_attempts.items():
            line = f"{ip}: {count} failed attempts\n"
            f.write(line)
            if count >= 3:
                warning = f"  ⚠️ WARNING: Possible brute-force attack from {ip}\n"
                f.write(warning)
    print(f"Report saved to {output_file}")

logs = read_log_file('sample.log')
failed = find_failed_logins(logs)
write_report(failed)

import re
ip_pattern =re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")
log_lines=["Request form 192.168.1.10" ,"Blocked 10.0.0.5","ok 172.16.0.1"]
for line in log_lines:
    match = ip_pattern.search(line)
    if match:
        print(match.group())

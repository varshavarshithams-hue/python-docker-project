import os
import socket
import datetime

print("=== SYSTEM INFO ===")
print("Time:", datetime.datetime.now())
print("Hostname:", socket.gethostname())
try:
    print("User:", os.getlogin())
except:
    # In some Docker environments, getlogin() might fail; 
    # this is a safe fallback.
    print("User:", os.environ.get('USER', 'root'))
print("Current Files:", os.listdir())

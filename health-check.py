import os

print("=== Server Health Check ===")

server_name = input("Enter Server Name: ")

print("\nChecking:", server_name)

print("\nSystem Uptime:")
os.system("uptime")

print("\nMemory Usage:")
os.system("free -h")

print("\nDisk Usage:")
os.system("df -h")

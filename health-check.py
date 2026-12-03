import os

print("=== Server Health Check ===")

server_name = input("Enter Server Name: ")

print("Checking:", server_name)

os.system("uptime")

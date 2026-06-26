import psutil

def check_cpu_threshold():
    cpu_threshold = int(input("Enter the cpu threshold"))

    current_cpu = psutil.cpu_percent(interval=1)
    print("Current CPU%: ",current_cpu)
    print()
    if current_cpu > cpu_threshold:
        print("Cpu is alert mail sent...")

    else:
        print("CPu is safe") 

check_cpu_threshold()

print(psutil.cpu_percent(interval=1))
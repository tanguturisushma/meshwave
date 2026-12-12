import psutil


def get_resource_usage():
    """Collect CPU and RAM usage information."""

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()

    resources = {
<<<<<<< HEAD
        "CPU Usage": cpu,
        "RAM Usage": ram.percent,
=======
        "CPU Usage": round(cpu, 2),
        "RAM Usage": round(ram.percent, 2),
>>>>>>> origin/main
        "Total RAM": round(ram.total / (1024 ** 3), 2),
        "Available RAM": round(ram.available / (1024 ** 3), 2),
        "Used RAM": round(ram.used / (1024 ** 3), 2)
    }

    return resources


def display_resource_usage(resources):
    """Display system resource information."""

<<<<<<< HEAD
    print("\n===== SYSTEM RESOURCE MONITOR =====")

    for name, value in resources.items():
        unit = " GB" if "RAM" in name and name != "RAM Usage" else "%"
        print(f"{name}: {value}{unit}")
=======
    if not isinstance(resources, dict):
        raise ValueError("Invalid resource data")

    print("\n===== SYSTEM RESOURCE MONITOR =====")

    for name, value in resources.items():

        if not isinstance(value, (int, float)):
            raise ValueError(f"Invalid value for {name}")

        if name in ("CPU Usage", "RAM Usage"):
            print(f"{name}: {value}%")
        else:
            print(f"{name}: {value} GB")
>>>>>>> origin/main

    print("===================================")


if __name__ == "__main__":
    try:
        resource_data = get_resource_usage()
        display_resource_usage(resource_data)

    except Exception as error:
<<<<<<< HEAD
        print("Error monitoring system resources:", error)
=======
        print("Error monitoring system resources:", error)
>>>>>>> origin/main

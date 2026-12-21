def get_positive(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Error: value must be greater than zero.")
        except ValueError:
            print("Error: please enter a number.")

num_files = int(get_positive("Number of files: "))

total_mb = 0
for i in range(1, num_files + 1):
    total_mb += get_positive(f"Size of file {i} (MB): ")

storage_gb = get_positive("Available storage (GB): ")
speed_mbps = get_positive("Speed (Mbps): ")

storage_mb = storage_gb * 1024
seconds = (total_mb * 8) / speed_mbps

print(f"Total size: {total_mb:.2f} MB")
print(f"Estimated time: {seconds:.1f} seconds")

if total_mb <= storage_mb:
    print("The backup FITS.")
else:
    print("The backup does NOT fit.")
"""Backup estimator (version 1, before the own feature)."""


def ask_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  Please enter a number.")
            continue
        if value <= 0:
            print("  Rejected: the value must be greater than zero.")
        else:
            return value


def main():
    print("=== Lab Backup Estimator ===")
    num_files = int(ask_positive_float("Number of files: "))
    total_mb = 0.0
    for i in range(1, num_files + 1):
        total_mb += ask_positive_float(f"Size of file {i} (MB): ")
    storage_gb = ask_positive_float("Available storage (GB): ")
    speed_mbps = ask_positive_float("Speed (Mbps): ")

    total_gb = total_mb / 1024
    seconds = (total_mb * 8) / speed_mbps
    print(f"\nTotal size: {total_mb:.2f} MB ({total_gb:.2f} GB)")
    print(f"Estimated time: {seconds:.1f} seconds")
    if total_gb <= storage_gb:
        print("The backup FITS.")
    else:
        print("The backup does NOT fit.")


main()


"""Backup estimator for the campus computer lab help desk.
Own feature: multiple backup copies + low-space warning.
1 GB = 1024 MB; time in seconds = (total MB * 8) / speed in Mbps.
"""


def ask_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")
            continue

        if value <= 0:
            print("  Rejected: the value must be greater than zero.")
        else:
            return value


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

    num_files = ask_positive_int("Number of files: ")

    total_mb = 0.0

    for i in range(1, num_files + 1):
        total_mb += ask_positive_float(f"Size of file {i} (MB): ")

    storage_gb = ask_positive_float("Available storage (GB): ")
    speed_mbps = ask_positive_float("Speed (Mbps): ")
    copies = ask_positive_int(
        "Number of backup copies (1 = single copy): "
    )

    needed_mb = total_mb * copies
    needed_gb = needed_mb / 1024

    seconds = (needed_mb * 8) / speed_mbps
    minutes, secs = divmod(seconds, 60)

    print("\n--- Result ---")
    print(f"Total size of files : {total_mb:.2f} MB")
    print(
        f"Total with {copies} copy/copies: "
        f"{needed_mb:.2f} MB ({needed_gb:.2f} GB)"
    )
    print(
        f"Estimated time      : {seconds:.1f} seconds "
        f"({int(minutes)} min {secs:.0f} s)"
    )

    if needed_gb <= storage_gb:
        remaining = storage_gb - needed_gb

        print(f"The backup FITS. Free space left: {remaining:.2f} GB")

        if remaining < 0.10 * storage_gb:
            print(
                "WARNING: less than 10% of the storage "
                "will be free."
            )
    else:
        print(
            f"The backup does NOT fit. "
            f"You need {needed_gb - storage_gb:.2f} GB more."
        )


main()

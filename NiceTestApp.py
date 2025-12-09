import argparse
import sys
import os
import platform
import socket
import psutil
from time import sleep 

# Specify external dependencies
EXTERNAL_DEPENDENCIES = ["psutil"]

def parse_arguments():
    """
    Parses command-line arguments: -logInfo and -help.
    """
    parser = argparse.ArgumentParser(
        prog='NiceTestApp.py',
        description='Displays and optionally logs computer system information.',
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        '-logInfo',
        action='store_true',
        help='If specified, the computer information will also be written to a log file.\n'
             'The log file will be named NiceTestApp.log in the same folder.'
    )

    parser.add_argument(
        '-help',
        action='store_true',
        help='When specified, displays this short message on the screen with the\n'
             'arguments that it supports and what they do, and then exits.'
    )

    args = parser.parse_args()

    if args.help:
        parser.print_help()
        sys.exit(0)

    return args

def get_system_information():
    """
    Gathers all required system information using psutil, with the final, fixed CPU sampling.
    """
    output_lines = []

    # --- System Metrics (Unchanged) ---
    computer_name = socket.getfqdn()
    output_lines.append(f"Computer Name: {computer_name}")

    total_memory_bytes = psutil.virtual_memory().total
    total_memory_gb = total_memory_bytes / (1024**3)
    output_lines.append(f"Total Physical Memory: {total_memory_gb:.2f} Gb")

    physical_processors = psutil.cpu_count(logical=False)
    output_lines.append(f"Total Number of Physical Processors: {physical_processors}")

    total_cores = psutil.cpu_count(logical=True)
    output_lines.append(f"Total Number of Cores: {total_cores}")

    hard_disk_devices = set()
    for part in psutil.disk_partitions(all=False):
        if 'cdrom' not in part.opts and 'removable' not in part.opts and 'loop' not in part.device:
            device_identifier = part.device.split('1')[0].split('2')[0].strip() 
            hard_disk_devices.add(device_identifier)

    total_hard_disks = len(hard_disk_devices)
    output_lines.append(f"Total Number of Hard Disks: {total_hard_disks}")

    # --- Top 5 processes in terms of CPU (Final, Robust Logic) ---
    output_lines.append("Top 5 processes in terms of CPU:")

    processes = []
    
    # 1. Take a fixed snapshot of ALL processes immediately
    try:
        # psutil.process_iter() yields process objects
        process_snapshot = list(psutil.process_iter(['name', 'cpu_percent']))
    except Exception:
        # Handle cases where process enumeration fails entirely
        output_lines.append("Error retrieving process list.")
        return output_lines
    
    # 2. Initialize the CPU counter for all processes in the snapshot
    for proc in process_snapshot:
        try:
            # First call to cpu_percent sets the baseline counter
            proc.cpu_percent(interval=None) 
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
            
    # 3. Wait for a meaningful interval (1 second) to accumulate usage data
    sleep(1.0) 

    # 4. Measure and collect CPU usage from the SAME snapshot
    for proc in process_snapshot:
        try:
            # Second call, interval=0 measures usage since the first call 1 second ago
            cpu_percent = proc.cpu_percent(interval=0)
            processes.append((cpu_percent, proc.name()))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Sort and filter (same as previous revision)
    processes.sort(key=lambda item: item[0], reverse=True)
    
    top_5_processes = []
    
    for cpu_percent, name in processes:
        if "System Idle Process" not in name:
            top_5_processes.append((cpu_percent, name))
        if len(top_5_processes) >= 5:
            break
            
    if len(top_5_processes) < 5 and processes and "System Idle Process" in processes[0][1]:
        top_5_processes.insert(0, processes[0]) 
            
    top_5_processes = top_5_processes[:5]

    # Format and append the top processes
    if not top_5_processes:
        output_lines.append("No active processes detected.")
    else:
        for i, (cpu_percent, name) in enumerate(top_5_processes):
            output_lines.append(f"Process{i+1}: {cpu_percent:.1f}% ({name})")

    return output_lines

def output_information(output_lines, log_info):
    """
    Displays the collected information and optionally writes it to a log file.
    """
    for line in output_lines:
        print(line)

    if log_info:
        log_file_name = "NiceTestApp.log"
        try:
            script_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
        except IndexError:
             script_dir = os.getcwd() 

        log_file_path = os.path.join(script_dir, log_file_name)

        try:
            with open(log_file_path, 'w') as f:
                f.write('\n'.join(output_lines) + '\n')
            print(f"\nInformation successfully logged to: {log_file_path}")
        except IOError as e:
            print(f"\nError writing to log file {log_file_path}: {e}")

if __name__ == "__main__":
    print(f"External Dependencies: {', '.join(EXTERNAL_DEPENDENCIES)}\n")

    args = parse_arguments()
    system_info = get_system_information()
    output_information(system_info, args.logInfo)
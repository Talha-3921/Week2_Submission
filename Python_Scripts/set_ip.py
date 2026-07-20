import argparse
import subprocess
import datetime
import os


def write_log(text):
    # Get the current date and time
    now = datetime.datetime.now()

    # Make the time look nice
    time_text = now.strftime("%Y-%m-%d %H:%M:%S")

    # Build the log line
    line = "[" + time_text + "] " + text + "\n"

    # Open the log file
    file = open("/var/log/ip-config.log", "a")

    # Write the line
    file.write(line)

    # Close the file
    file.close()


def make_yaml(ip, gateway, iface):
    # Build the Netplan YAML
    text = f"""network:
  version: 2
  renderer: NetworkManager
  ethernets:
    {iface}:
      dhcp4: false
      addresses:
        - {ip}
      routes:
        - to: default
          via: {gateway}
          metric: 500
      nameservers:
        addresses:
          - 1.1.1.1
          - 8.8.8.8
"""

    # Return the finished YAML
    return text


def write_file(text):
    # Open the netplan file
    file = open("/etc/netplan/01-netcfg.yaml", "w")

    # Write the YAML text
    file.write(text)

    # Close the file
    file.close()

    # Secure the permissions
    os.chmod("/etc/netplan/01-netcfg.yaml", 0o600)


def run_command(command):
    # Print the command so the student can see it
    print("Running command: " + command)

    # Run the command with the shell
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

    # Show normal output if there is any
    if result.stdout != "":
        print(result.stdout)

    # Show error output if there is any
    if result.stderr != "":
        print(result.stderr)

    # Return the command result
    return result


def main():
    # Create the argument parser
    parser = argparse.ArgumentParser()

    # Add the IP argument
    parser.add_argument("--ip", required=True)

    # Add the gateway argument
    parser.add_argument("--gw", required=True)

    # Add the interface argument
    parser.add_argument("--iface", required=True)

    # Read the arguments
    args = parser.parse_args()

    # Save the values in simple variables
    ip = args.ip
    gateway = args.gw
    iface = args.iface

    # Show what the script will do
    print("Starting IP configuration")
    print("IP address: " + ip)
    print("Gateway: " + gateway)
    print("Interface: " + iface)

    # Check if the script is running as root
    if os.geteuid() != 0:
        print("Error: run this script with sudo")
        write_log("FAILED because script was not run as root")
        return

    # Create the YAML text
    yaml_text = make_yaml(ip, gateway, iface)

    # Print the YAML text
    print("Writing this Netplan config:")
    print(yaml_text)

    # Write the YAML file
    write_file(yaml_text)

    write_log(
        "Wrote /etc/netplan/01-netcfg.yaml for "
        + iface
        + " with "
        + ip
    )

    # Run netplan generate
    result = run_command("netplan generate")

    # Check if generate worked
    if result.returncode != 0:
        print("netplan generate failed")
        write_log("FAILED netplan generate for " + iface)
        return

    # Run netplan apply
    result = run_command("netplan apply")

    # Check if apply worked
    if result.returncode != 0:
        print("netplan apply failed")
        write_log("FAILED netplan apply for " + iface)
        return

    # Print success message
    print("IP configuration completed successfully")

    # Write success to the log file
    write_log(
        "SUCCESS configured "
        + iface
        + " with "
        + ip
        + " gateway "
        + gateway
    )


main()

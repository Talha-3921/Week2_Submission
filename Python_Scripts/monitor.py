import subprocess
import datetime
import time
import smtplib
import requests


def check_ping():
    print("Checking ping to web server")

    # Run one ping packet
    result = subprocess.run(
        "ping -c 1 -W 2 192.168.56.10",
        shell=True,
        capture_output=True,
        text=True
    )

    # Check if ping worked
    if result.returncode == 0:
        print("Ping worked")
        status = "OK"
    else:
        print("Ping failed")
        status = "FAILED"

    # Return the status
    return status


def check_http():
    print("Checking HTTP web page")

    # Start with a failed status
    status = "HTTP FAILED"

    # Try to open the web page
    try:
        result = requests.get("http://192.168.56.10:8080", timeout=5)
        code = result.status_code
        print("HTTP status code: " + str(code))

        # Check if the status code is 200
        if code == 200:
            status = "HTTP 200 OK"
        else:
            status = "HTTP " + str(code) + " FAILED"

    # If requests has an error, print it
    except Exception as error:
        print("HTTP check error:")
        print(error)
        status = "HTTP FAILED"

    # Return the status
    return status


def check_syslog():
    print("Checking syslog container")

    # Make a simple test message
    message = "week2 monitor syslog test"

    # Send the syslog message to the local logger container
    send = subprocess.run(
        "logger -n 127.0.0.1 -P 514 -d -t week2 '" + message + "'",
        shell=True,
        capture_output=True,
        text=True
    )

    # Show if logger command had an error
    if send.returncode != 0:
        print("logger command failed")
        print(send.stderr)
        return "SYSLOG FAILED"

    # Wait a little so Docker logs can update
    time.sleep(2)

    # Read docker logs from the logger container
    result = subprocess.run(
        "docker logs logger",
        shell=True,
        capture_output=True,
        text=True
    )

    # Combine stdout and stderr just in case Docker writes to either one
    output = result.stdout + result.stderr

    # Check if the message is in the logs
    if message in output:
        print("Syslog message was received")
        status = "SYSLOG RECEIVED"
    else:
        print("Syslog message was not found")
        status = "SYSLOG FAILED"

    # Return the status
    return status


def send_email(line):
    print("Trying to send alert email to local debug SMTP server")

    # Create the email text
    message = "Subject: Week2 Lab Alert\n\n" + line

    # Try to send the email
    try:
        server = smtplib.SMTP("127.0.0.1", 1025)
        server.sendmail("lab@local", "student@local", message)
        server.quit()
        print("Alert email sent")

    # Print the error if email does not work
    except Exception as error:
        print("Email was not sent")
        print(error)


def write_health_log(line):
    # Open the healthcheck log file
    file = open("healthcheck.log", "a")

    # Write one line
    file.write(line + "\n")

    # Close the file
    file.close()


def main():
    # Print starting message
    print("Starting health monitor")

    # Run ping check
    ping_status = check_ping()

    # Run HTTP check
    http_status = check_http()

    # Run syslog check
    syslog_status = check_syslog()

    # Get current time
    now = datetime.datetime.now()

    # Format current time
    time_text = now.strftime("%Y-%m-%d %H:%M:%S")

    # Build the final log line
    line = (
        "[" + time_text + "] "
        + "PING web 192.168.56.10 "
        + ping_status
        + " | "
        + http_status
        + " | "
        + syslog_status
    )

    # Print the line
    print(line)

    # Write the line to the log file
    write_health_log(line)

    # If anything failed, send email
    if (
        ping_status != "OK"
        or http_status != "HTTP 200 OK"
        or syslog_status != "SYSLOG RECEIVED"
    ):
        send_email(line)
    else:
        print("All checks passed")


main()

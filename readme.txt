Project Overview
----------------
This project demonstrates a small DevSecOps lab environment built using VMware Workstation Pro, Ubuntu 22.04, Docker, Docker Compose, and Python.

The lab consists of two virtual machines connected through a VMware Host-Only network:

• infra-server (Ubuntu Server 22.04)
  - Static IP: 192.168.56.10
  - Runs an Nginx web server in Docker
  - Web available at http://192.168.56.10:8080

• admin-tools (Ubuntu Desktop 22.04)
  - Static IP: 192.168.56.20
  - Runs a Syslog-NG container
  - Executes Python automation and monitoring scripts

Project Structure
-----------------
Week2_Submission/
├── Week2_Lab_Report.pdf
├── README.txt
├── Diagrams/
│   └── network_topology.png
├── Docker_Configs/
│   ├── admin-tools-compose.yml
│   └── infra-server-compose.yml
│   └── admin-tools-syslog-ng.conf
├── Output_Logs/
│   ├── healthcheck.log
│   └── ip-config.log
├── Python_Scripts/
│   ├── monitor.py
│   └── set_ip.py
└── Screenshots/
    ├── task1_vm_ips.png
    ├── task2_nginx_browser.png
    ├── task3_script_run.png
    ├── bonus_http_capture.png
    ├── bonus_icmp_capture.png
    ├── bonus_syslog_capture.png
    └── bonus_smpt_mail.png

Lab Components
--------------
• VMware Workstation Pro
• Ubuntu Server 22.04 (infra-server)
• Ubuntu Desktop 22.04 (admin-tools)
• Docker Engine & Docker Compose
• Nginx
• Syslog-NG
• Python 3

Network Configuration
---------------------
Host-Only Network: 192.168.56.0/24

Windows Host
  IP: 192.168.56.1

infra-server
  IP: 192.168.56.10/24
  Service: Nginx
  Host Port: 8080
  Container IP: 172.20.0.10

admin-tools
  IP: 192.168.56.20/24
  Service: Syslog-NG
  UDP Port: 514
  Container IP: 172.21.0.20

Python Scripts
--------------
set_ip.py
- Generates Netplan configuration
- Applies static IP settings
- Logs configuration changes to /var/log/ip-config.log

monitor.py
- Checks ICMP connectivity
- Verifies HTTP service availability
- Tests Syslog message delivery
- Records results in healthcheck.log
- Sends an SMTP alert if a check fails

How to Run
----------
1. Start both virtual machines.
2. Start Docker services on each VM.
3. Deploy the containers using the provided Docker Compose files.
4. Run set_ip.py (if network configuration is required).
5. Run monitor.py from the admin-tools VM to verify lab health.
6. Refer to Week2_Lab_Report.pdf for complete setup steps, explanations, packet analysis, and results.
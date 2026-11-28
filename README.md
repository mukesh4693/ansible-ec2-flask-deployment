# AWS EC2 Configuration Management & Flask Application Deployment Using Ansible

![AWS](https://img.shields.io/badge/AWS-EC2-orange?logo=amazonaws)
![Ansible](https://img.shields.io/badge/Automation-Ansible-red?logo=ansible)
![Ubuntu](https://img.shields.io/badge/OS-Ubuntu-E95420?logo=ubuntu)
![Python](https://img.shields.io/badge/Backend-Python-3776AB?logo=python)
![Flask](https://img.shields.io/badge/Framework-Flask-black?logo=flask)
![Nginx](https://img.shields.io/badge/Web_Server-Nginx-009639?logo=nginx)

## 📌 Project Overview

This project demonstrates the automation of configuration management and application deployment across multiple AWS EC2 instances using **Ansible**.

A Python Flask web application is deployed on two Ubuntu EC2 instances. Ansible automates server configuration, package installation, application deployment, Gunicorn configuration, and Nginx setup.

The main objective is to eliminate repetitive manual server configuration and achieve consistent, scalable, and reliable application deployment.

## 🏗️ Architecture

The infrastructure consists of one Ansible Control Node and two managed EC2 instances.

```text
                  AWS CLOUD
                      |
             Ansible Control Node
                 (Ubuntu EC2)
                      |
                 SSH Connection
                      |
             Ansible Inventory
                      |
             +--------+--------+
             |                 |
          Web Server 1      Web Server 2
          (Ubuntu EC2)      (Ubuntu EC2)
             |                 |
           Nginx             Nginx
             |                 |
          Gunicorn          Gunicorn
             |                 |
          Flask App         Flask App
```

**Deployment workflow:**

1. Ansible connects to both EC2 instances through SSH.
2. Installs required system packages.
3. Configures Python and application dependencies.
4. Deploys the Flask application.
5. Configures Gunicorn as the application server.
6. Creates and enables a systemd service.
7. Configures Nginx as a reverse proxy.
8. Starts and verifies the application on both instances.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| AWS EC2 | Cloud infrastructure |
| Ubuntu | Operating system |
| Ansible | Configuration management and automation |
| YAML | Ansible playbooks and configuration |
| Python | Application development |
| Flask | Web application framework |
| Gunicorn | Python WSGI application server |
| Nginx | Reverse proxy and web server |
| SSH | Secure server connectivity |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
ansible-ec2-deployment/
│
├── inventory/
│   └── hosts.ini
│
├── roles/
│   ├── common/
│   │   └── tasks/
│   │       └── main.yml
│   │
│   ├── python/
│   │   └── tasks/
│   │       └── main.yml
│   │
│   ├── flask/
│   │   ├── tasks/
│   │   │   └── main.yml
│   │   ├── templates/
│   │   │   └── app.service.j2
│   │   └── files/
│   │
│   └── nginx/
│       ├── tasks/
│       │   └── main.yml
│       └── templates/
│           └── flask.conf.j2
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── playbooks/
│   └── deploy.yml
│
├── ansible.cfg
│
└── README.md
```

*Note: Adjust the directory structure to match your actual repository.*

## ⚙️ Implementation Steps

### 1. AWS EC2 Infrastructure Setup

- Created one Ubuntu EC2 instance as the Ansible Control Node.
- Created two Ubuntu EC2 instances as managed web servers.
- Configured security groups to allow required SSH and HTTP traffic.
- Configured SSH key-based authentication between the control node and managed instances.

### 2. Ansible Installation

Installed Ansible on the control node.

```bash
sudo apt update
sudo apt install ansible -y
```

Verified the installation:

```bash
ansible --version
```

### 3. Inventory Configuration

Created an inventory file to define the managed EC2 instances.

**File: `inventory/hosts.ini`**

```ini
[webservers]
web1 ansible_host=EC2_PUBLIC_IP_1 ansible_user=ubuntu
web2 ansible_host=EC2_PUBLIC_IP_2 ansible_user=ubuntu
```

### 4. Verify SSH Connectivity

Tested connectivity between the Ansible control node and both managed instances.

```bash
ansible webservers -i inventory/hosts.ini -m ping
```

Expected output:

```text
web1 | SUCCESS => {
    "changed": false,
    "ping": "pong"
}

web2 | SUCCESS => {
    "changed": false,
    "ping": "pong"
}
```

### 5. Ansible Roles Implementation

Created reusable Ansible roles to organize configuration management tasks.

- **Common Role:** Updates package repositories and installs essential system utilities.
- **Python Role:** Installs Python and required dependencies.
- **Flask Role:** Deploys the Flask application and configures Gunicorn with systemd.
- **Nginx Role:** Installs and configures Nginx as a reverse proxy.

### 6. Flask Application Deployment

Developed a Python Flask application and deployed it to both EC2 instances.

Example Flask application:

```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Flask Application Deployed Successfully!"

if __name__ == '__main__':
    app.run()
```

Installed application dependencies:

```bash
pip install -r requirements.txt
```

### 7. Gunicorn and Systemd Configuration

Configured Gunicorn to serve the Flask application.

Created a systemd service to manage the application lifecycle.

The service is configured to:

- Start the Flask application automatically.
- Run Gunicorn as the application server.
- Restart the service if it fails.
- Start automatically when the server boots.

### 8. Nginx Configuration

Installed and configured Nginx as a reverse proxy.

Nginx forwards incoming HTTP requests to the Gunicorn application server.

**Request flow:**

```text
User Browser
     |
     | HTTP Request
     |
   Nginx
     |
     | Reverse Proxy
     |
  Gunicorn
     |
     |
 Flask Application
     |
 HTTP Response
     |
   Nginx
     |
 User Browser
```

### 9. Automated Deployment

Executed the Ansible deployment playbook:

```bash
ansible-playbook -i inventory/hosts.ini playbooks/deploy.yml
```

Ansible performs the deployment tasks on both managed EC2 instances without requiring manual configuration on each server.

## ✅ Verification and Testing

### Check Ansible Connectivity

```bash
ansible webservers -i inventory/hosts.ini -m ping
```

### Check Server Uptime

```bash
ansible webservers -i inventory/hosts.ini -m command -a "uptime"
```

### Check Nginx Status

```bash
ansible webservers -i inventory/hosts.ini -m command -a "systemctl status nginx"
```

### Check Flask Application Service

```bash
ansible webservers -i inventory/hosts.ini -m command -a "systemctl status flask"
```

*Replace `flask` with the actual systemd service name if different.*

### Verify Application in Browser

Access the application using the public IP addresses of both web servers:

```text
http://EC2_PUBLIC_IP_1
http://EC2_PUBLIC_IP_2
```

Expected response:

```text
Flask Application Deployed Successfully!
```

## 🎯 Project Outcome

Successfully automated the deployment of a Python Flask web application across two AWS EC2 Ubuntu instances using Ansible.

The project demonstrates:

- Multi-server configuration management.
- SSH-based communication between Ansible nodes.
- Reusable Ansible roles.
- Automated package installation.
- Flask application deployment.
- Gunicorn application server configuration.
- Nginx reverse proxy setup.
- systemd service management.
- Consistent deployment across multiple servers.

## 📚 Key Learnings

Through this project, I gained practical experience in:

- Managing multiple AWS EC2 instances.
- Configuring SSH connectivity.
- Writing Ansible inventories and YAML playbooks.
- Creating reusable Ansible roles.
- Automating Linux server configuration.
- Deploying Python web applications.
- Configuring Nginx and Gunicorn.
- Managing services using systemd.
- Implementing infrastructure automation using DevOps practices.

## 🚀 Future Improvements

- Integrate Ansible deployment with Jenkins CI/CD.
- Store application source code in GitHub and automate deployment from the repository.
- Configure an AWS Application Load Balancer.
- Implement HTTPS using SSL/TLS certificates.
- Use Ansible Vault to manage sensitive credentials.
- Add monitoring and centralized logging.
- Provision infrastructure automatically using Terraform.

## 👨‍💻 Author

**DevOps & Cloud Engineering Project**

Built to gain hands-on experience with AWS, Ansible, Linux administration, and automated application deployment.

---

⭐ If you find this project useful, feel free to star the repository!

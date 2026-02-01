Kubernetes Environment Setup Script (Ubuntu)

This script installs and configures the following tools on Ubuntu:

Docker

kubectl

Minikube

Helm

Bash completion

Starts Minikube automatically

📌 File

setup_k8s_env.py – Python script to automate Kubernetes tool setup.

✅ Prerequisites

Before running the script, ensure:

Ubuntu OS (20.04+, 22.04, or 24.04 recommended)

Python 3 installed

python3 --version


Sudo privileges

Internet access

If Python is not installed:

sudo apt update
sudo apt install -y python3 python3-pip

▶️ How to Run the Script

Make the script executable:

chmod +x setup_k8s_env.py


Run the script:

python3 setup_k8s_env.py

⚠️ Important Note (Docker Permissions)

After Docker installation, your user is added to the docker group.
You must log out and log back in (or run newgrp docker) for the changes to take effect.

If Minikube fails due to Docker permissions, run:

sudo usermod -aG docker $USER
newgrp docker


Then re-run:

minikube start --driver=docker

🧪 Verify Installation

After script completion, verify:

docker --version
kubectl version --client
minikube version
helm version


Check cluster:

kubectl get nodes

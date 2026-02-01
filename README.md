# 🐳 Kubernetes Environment Setup Script (Ubuntu)

This script installs and configures the following tools on Ubuntu:

- Docker
- kubectl
- Minikube
- Helm
- Bash completion
- Starts Minikube automatically

---

## 📌 File

- `setup_k8s_env.py` – Python script to automate Kubernetes tool setup.

---

## ✅ Prerequisites

Before running the script, ensure:

1. **Ubuntu OS** (20.04+, 22.04, or 24.04 recommended)
2. **Python 3 installed**
   ```bash
   python3 --version


   How to Run the Script

Make the script executable:

chmod +x setup_k8s_env.py


Run the script:

python3 setup_k8s_env.py


The script will:

Install Docker

Install kubectl

Install Minikube

Install Helm

Enable bash completion

Start Minikube

⚠️ Important Notes
Docker Permissions

After Docker installation, your user is added to the docker group. You must log out and log back in (or run newgrp docker) for the changes to take effect.

If Minikube fails due to Docker permissions, run:

sudo usermod -aG docker $USER
newgrp docker


Then retry:

minikube start --driver=docker

Minikube Drivers

Minikube supports multiple drivers. If Docker cannot be used, you can install an alternative:

KVM:

sudo apt install -y qemu-kvm libvirt-daemon-system libvirt-clients bridge-utils
sudo usermod -aG libvirt $USER
newgrp libvirt
minikube start --driver=kvm2


Podman, VirtualBox, or QEMU can also be used if installed.

🧪 Verify Installation

After the script completes, verify your installation:

docker --version
kubectl version --client
minikube version
helm version


Check the cluster status:

kubectl get nodes


You should see a Minikube node running.

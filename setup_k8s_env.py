import subprocess
import sys

def run(cmd):
    print(f"\n👉 Running: {cmd}")
    subprocess.run(cmd, shell=True, check=True)

def install_docker():
    run("sudo apt update")
    run("sudo apt install -y ca-certificates curl gnupg lsb-release")
    run("curl -fsSL https://get.docker.com | sudo bash")
    run("sudo usermod -aG docker $USER")
    print("✅ Docker installed. Log out and log back in to apply docker group changes.")

def install_kubectl():
    run("curl -LO https://storage.googleapis.com/kubernetes-release/release/$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)/bin/linux/amd64/kubectl")
    run("chmod +x kubectl")
    run("sudo mv kubectl /usr/local/bin/")
    print("✅ kubectl installed.")

def install_minikube():
    run("curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64")
    run("chmod +x minikube-linux-amd64")
    run("sudo mv minikube-linux-amd64 /usr/local/bin/minikube")
    print("✅ Minikube installed.")

def install_helm():
    run("curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash")
    print("✅ Helm installed.")

def enable_bash_completion():
    run("sudo apt install -y bash-completion")
    run("kubectl completion bash | sudo tee /etc/bash_completion.d/kubectl > /dev/null")
    run("helm completion bash | sudo tee /etc/bash_completion.d/helm > /dev/null")
    print("✅ Bash completion enabled.")

def start_minikube():
    run("minikube start --driver=docker")
    print("🚀 Minikube cluster started.")

def main():
    try:
        install_docker()
        install_kubectl()
        install_minikube()
        install_helm()
        enable_bash_completion()
        start_minikube()
        print("\n🎉 Kubernetes environment setup complete!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

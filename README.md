# 🛡️ SecureNet Automator

**SecureNet Automator** is a comprehensive Python-based network automation and security response platform. Designed to streamline network management and accelerate incident response, this tool provides a centralized graphical interface to manage Cisco devices via SSH, execute configuration changes, and perform automated backups.

## 🎯 Strategic Integration (The SOAR Ecosystem)
This project is engineered to act as the **Automated Response Module** within a broader cybersecurity ecosystem. It is designed to integrate directly with my primary graduation project: the **AI-Driven Smart Firewall**. 

* **The Vision:** While the AI Firewall detects unconventional network anomalies and zero-day threats using machine learning, *SecureNet Automator* acts as the hands-on response unit—automatically deploying ACLs or shutting down compromised ports across the infrastructure in seconds without manual intervention.

## ✨ Core Features
* **Automated Device Management:** Execute show commands and configuration changes across single devices or predefined network groups.
* **Encrypted Credential Storage:** Utilizes `passlib` for secure hashing of device authentication credentials.
* **Disaster Recovery:** Built-in TFTP functionality for automated, one-click network-wide configuration backups and restorations.
* **Dynamic Environment Execution:** Engineered with clean, cross-platform OS paths ensuring seamless execution on any Linux/Windows environment.
* **Cyber-Dark GUI:** Built with `customtkinter` to provide a highly responsive, professional dark-mode interface for network administrators.

## 🛠️ Technology Stack
* **Language:** Python 3.12
* **Network Automation:** `netmiko`, `paramiko`, `textfsm`
* **Security & Crypto:** `passlib`, `bcrypt`
* **UI & Data:** `customtkinter`, `sqlite3`

## 📸 Interface Sneak Peek
<img width="1409" height="821" alt="Screenshot from 2026-06-13 06-14-42" src="https://github.com/user-attachments/assets/0ac0c846-0640-4a3e-a3a3-d6e64d5e9649" />

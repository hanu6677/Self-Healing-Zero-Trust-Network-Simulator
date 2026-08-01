# Zero Trust Network Security Simulator

## 1. Project Overview
This project is a Zero Trust network security simulator designed for learning, demonstration, testing, and research in cybersecurity. It creates a virtual environment where users can observe network traffic, enforce access-control policies, and detect suspicious behavior such as port scanning, brute-force attempts, floods, data exfiltration, and unusual traffic patterns.

The main purpose of this project is to demonstrate how Zero Trust principles work in practice. In a Zero Trust model, no user, device, or service is trusted by default. Every request is evaluated before access is granted.

This repository combines:
- Zero Trust policy enforcement using Open Policy Agent (OPA) and Rego
- Threat detection using signature rules and machine learning
- A live monitoring dashboard built with Streamlit
- A small Docker-based network simulation for realistic testing

## 2. What This Project Does
The system simulates a miniature network and helps users understand how modern security systems monitor and respond to suspicious activity.

It provides a practical environment to:
- Observe network traffic and packets
- Enforce access control using policy rules
- Detect known attack patterns
- Identify abnormal behavior using machine-learning-based anomaly detection
- Visualize alerts and security activity on a dashboard

In simple terms, this project shows how security monitoring, access control, and threat detection can work together in a controlled environment.

## 3. Main Objectives
The main objectives of this project are:
1. To explain Zero Trust access-control principles clearly.
2. To demonstrate how basic network threats can be detected.
3. To provide a simple, educational platform for cybersecurity students and researchers.
4. To show how policy-based controls and behavior-based detection can complement each other.
5. To create a safe lab environment where attacks can be simulated without affecting real systems.

## 4. Key Features
This project includes the following major features:
- Simulated network environment using Docker containers
- Containerized services such as client, attacker, and web servers
- Zero Trust access policy enforcement using OPA and Rego
- Packet monitoring and analysis
- Signature-based detection for common threats
- Machine-learning-based anomaly detection
- Alert generation and logging
- Interactive Streamlit dashboard for live monitoring
- Automated tests for detection logic

## 5. Project Architecture
The project is organized into several important components:

### 5.1 Application Layer
- app.py
  - Main application file
  - Contains the Streamlit dashboard
  - Implements the threat detection engine
  - Defines packet models, alert classes, and attack logic

### 5.2 Policy Layer
- policies/auth.rego
  - Defines the access-control policy rules
  - Used by OPA to decide whether a request should be allowed or denied

### 5.3 Simulation Layer
- docker-compose.yaml
  - Creates a small virtual network with containerized services
  - Includes client, attacker, and web server containers

### 5.4 Logging and Analysis Layer
- security_logs/
  - Stores sample security logs and alerts
  - Useful for testing, analysis, and visualization

### 5.5 Testing Layer
- tests/
  - Contains automated unit tests for detection methods

## 6. Technologies Used
The project uses the following technologies:
- Python 3.10+
- Streamlit for the web-based monitoring dashboard
- Pandas and NumPy for data handling
- Scikit-learn for anomaly detection
- Matplotlib for charts and visualizations
- Docker Compose for containerization
- OPA / Rego for policy evaluation
- Requests for policy requests to OPA

## 7. Installation and Setup
### 7.1 Prerequisites
Before running the project, ensure that you have:
- Python 3.10 or later installed
- Docker Desktop installed and running
- Internet access if dependencies need to be downloaded
- Windows PowerShell or a similar terminal

### 7.2 Clone the Repository
```bash
git clone <repository-url>
cd zero-trust
```

### 7.3 Create a Virtual Environment
On Windows PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 7.4 Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 7.5 Start the Docker Network
```bash
docker compose up -d
```

## 8. How to Run the Project
### 8.1 Start the Dashboard
Run the following command:
```bash
streamlit run app.py
```

Then open the URL shown by Streamlit in your browser.

### 8.2 Test Access Policy Separately
You can also test policy evaluation using:
```bash
python main.py
```

This checks whether sample requests are allowed or denied according to the configured policy.

### 8.3 Run the Test Suite
```bash
pytest -q
```

## 9. How the System Works
The project works in three main layers:

### 9.1 Traffic Observation
Network traffic is observed and converted into packet-like records. These records contain information such as:
- Source IP
- Destination IP
- Protocol
- Ports
- Packet size
- TTL
- Flags

### 9.2 Threat Detection
Each packet is checked against multiple detection methods:
- Port scan detection
- Brute-force detection
- Flood detection
- Data exfiltration detection
- Malicious IP detection
- Protocol anomaly detection
- Machine-learning-based anomaly detection

### 9.3 Policy Enforcement and Alerting
The system evaluates access requests through OPA and produces alerts when suspicious behavior is detected. These alerts are logged and displayed in the dashboard.

## 10. Threat Detection Methods
The project includes several detection techniques:

### 10.1 Port Scan Detection
This detects when a source IP contacts many ports in a short period, which is often a sign of reconnaissance.

### 10.2 Brute Force Detection
This detects repeated login-like attempts against common administrative ports such as SSH, Telnet, or RDP.

### 10.3 Flood Detection
This identifies abnormal packet rates that may indicate SYN floods, UDP floods, or ICMP floods.

### 10.4 Data Exfiltration Detection
This looks for sustained large outbound transfers from internal hosts to external destinations, which may indicate sensitive data being stolen.

### 10.5 Anomaly Detection
The machine learning component looks for abnormal patterns that do not match normal behavior. This helps detect unknown or zero-day-like activity.

## 11. Use Cases and Applications
This project is useful in many scenarios:
- Cybersecurity education and training
- Classroom demonstrations of Zero Trust security
- Lab-based learning of intrusion detection systems
- Teaching network monitoring concepts
- Showing how access policies and threat detection work together
- Building beginner-friendly prototypes for security dashboards
- Supporting academic and research work in network security

## 12. Uses of This Project
The project can be used for the following purposes:
1. Demonstrating how Zero Trust principles work in a real-world-like environment.
2. Teaching students how attacks are detected and classified.
3. Testing access-control policies before deploying them in real networks.
4. Exploring network security monitoring in a safe sandbox.
5. Building a simple foundation for more advanced security tools.
6. Understanding the relationship between firewall-style control and behavior-based detection.

## 13. Benefits of This Project
The project offers several benefits:
- Easy to understand for beginners
- Safe and isolated simulation environment
- Helps users learn Zero Trust concepts practically
- Provides a visual dashboard for monitoring activity
- Shows how detection logic works in a simplified but meaningful way
- Good for training, experiments, and presentations
- Simple enough to run locally without needing a complex enterprise setup

## 14. Advantages of This Project
The advantages include:
- No real production systems are affected during testing
- Useful for educational and research purposes
- Modular and easy to extend
- Combines policy-based and behavior-based security methods
- Provides clear alerts and logs for analysis
- Helps users understand the flow from packet capture to alert generation
- Suitable for presenting security ideas to students or stakeholders

## 15. Disadvantages and Limitations
Although the project is useful, it also has limitations:
- It is a simulation, not a full enterprise security platform
- It cannot fully replace real firewalls, SIEM systems, or endpoint protection tools
- The detection logic is simplified compared to production-grade systems
- The traffic data and attack patterns are synthetic and limited
- Some features depend on proper Python and Docker setup
- The current policy file is intentionally broad for demonstration purposes and should be tightened for real use

## 16. Security Notes
This project is meant for educational and testing use. It should not be treated as a complete security solution. In a real environment, you would need stronger controls, stronger monitoring, logging, incident response processes, and production-grade security tooling.

## 17. Future Improvements
Possible future improvements include:
- Integration with real packet capture tools
- More advanced attack simulation scenarios
- Better dashboard charts and reporting
- Improved machine learning models
- Integration with real-time log sources and SIEM platforms
- Stronger and more realistic OPA policies
- Support for multi-user or multi-host simulation

## 18. Conclusion
This project is a practical introduction to Zero Trust security, network monitoring, and basic threat detection. It is especially useful for learning, demonstrations, and early-stage research. Although it is not a replacement for enterprise security systems, it gives a clear and safe way to understand how modern security tools work together to protect networks.

## 19. Summary
In summary, this project provides:
- A simple educational environment
- A visual monitoring experience
- A basic Zero Trust model
- A threat-detection framework
- A foundation for further cybersecurity experimentation

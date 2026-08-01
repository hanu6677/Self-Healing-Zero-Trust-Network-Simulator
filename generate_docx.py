from docx import Document
from docx.shared import Inches, Pt
from pathlib import Path

content = '''Zero Trust Network Security Simulator

1. Project Overview
This project is a Zero Trust network security simulator designed for learning, demonstration, testing, and research in cybersecurity. It creates a virtual environment where users can observe network traffic, enforce access-control policies, and detect suspicious behavior such as port scanning, brute-force attempts, floods, data exfiltration, and unusual traffic patterns.

The main purpose of this project is to demonstrate how Zero Trust principles work in practice. In a Zero Trust model, no user, device, or service is trusted by default. Every request is evaluated before access is granted.

This repository combines:
- Zero Trust policy enforcement using Open Policy Agent (OPA) and Rego
- Threat detection using signature rules and machine learning
- A live monitoring dashboard built with Streamlit
- A small Docker-based network simulation for realistic testing

2. What This Project Does
The system simulates a miniature network and helps users understand how modern security systems monitor and respond to suspicious activity.

It provides a practical environment to:
- Observe network traffic and packets
- Enforce access control using policy rules
- Detect known attack patterns
- Identify abnormal behavior using machine-learning-based anomaly detection
- Visualize alerts and security activity on a dashboard

3. Main Objectives
The main objectives of this project are:
1. To explain Zero Trust access-control principles clearly.
2. To demonstrate how basic network threats can be detected.
3. To provide a simple, educational platform for cybersecurity students and researchers.
4. To show how policy-based controls and behavior-based detection can complement each other.
5. To create a safe lab environment where attacks can be simulated without affecting real systems.

4. Key Features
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

5. Project Architecture
The project is organized into several important components:

5.1 Application Layer
- app.py: Main application file, contains the Streamlit dashboard, threat detection engine, and packet models.

5.2 Policy Layer
- policies/auth.rego: Defines the access-control policy rules used by OPA.

5.3 Simulation Layer
- docker-compose.yaml: Creates a small virtual network with containerized services.

5.4 Logging and Analysis Layer
- security_logs/: Stores sample security logs and alerts for analysis.

5.5 Testing Layer
- tests/: Contains automated unit tests for detection methods.

6. Technologies Used
The project uses the following technologies:
- Python 3.10+
- Streamlit for the web-based monitoring dashboard
- Pandas and NumPy for data handling
- Scikit-learn for anomaly detection
- Matplotlib for charts and visualizations
- Docker Compose for containerization
- OPA / Rego for policy evaluation
- Requests for policy requests to OPA

7. Installation and Setup
7.1 Prerequisites
Before running the project, ensure that you have:
- Python 3.10 or later installed
- Docker Desktop installed and running
- Internet access if dependencies need to be downloaded
- Windows PowerShell or a similar terminal

7.2 Clone the Repository
Use the following commands:
- git clone <repository-url>
- cd zero-trust

7.3 Create a Virtual Environment
On Windows PowerShell:
- python -m venv .venv
- .\\.venv\\Scripts\\Activate.ps1

7.4 Install Python Dependencies
- pip install -r requirements.txt

7.5 Start the Docker Network
- docker compose up -d

8. How to Run the Project
8.1 Start the Dashboard
Run the following command:
- streamlit run app.py

8.2 Test Access Policy Separately
Use:
- python main.py

8.3 Run the Test Suite
- pytest -q

9. How the System Works
The project works in three main layers:
- Traffic Observation
- Threat Detection
- Policy Enforcement and Alerting

10. Threat Detection Methods
The project includes several detection techniques:
- Port Scan Detection
- Brute Force Detection
- Flood Detection
- Data Exfiltration Detection
- Anomaly Detection

11. Use Cases and Applications
This project is useful in many scenarios:
- Cybersecurity education and training
- Classroom demonstrations of Zero Trust security
- Lab-based learning of intrusion detection systems
- Teaching network monitoring concepts
- Showing how access policies and threat detection work together
- Building beginner-friendly prototypes for security dashboards
- Supporting academic and research work in network security

12. Uses of This Project
The project can be used for the following purposes:
1. Demonstrating how Zero Trust principles work in a real-world-like environment.
2. Teaching students how attacks are detected and classified.
3. Testing access-control policies before deploying them in real networks.
4. Exploring network security monitoring in a safe sandbox.
5. Building a simple foundation for more advanced security tools.
6. Understanding the relationship between firewall-style control and behavior-based detection.

13. Benefits of This Project
The project offers several benefits:
- Easy to understand for beginners
- Safe and isolated simulation environment
- Helps users learn Zero Trust concepts practically
- Provides a visual dashboard for monitoring activity
- Shows how detection logic works in a simplified but meaningful way
- Good for training, experiments, and presentations
- Simple enough to run locally without needing a complex enterprise setup

14. Advantages of This Project
The advantages include:
- No real production systems are affected during testing
- Useful for educational and research purposes
- Modular and easy to extend
- Combines policy-based and behavior-based security methods
- Provides clear alerts and logs for analysis
- Helps users understand the flow from packet capture to alert generation
- Suitable for presenting security ideas to students or stakeholders

15. Disadvantages and Limitations
Although the project is useful, it also has limitations:
- It is a simulation, not a full enterprise security platform
- It cannot fully replace real firewalls, SIEM systems, or endpoint protection tools
- The detection logic is simplified compared to production-grade systems
- The traffic data and attack patterns are synthetic and limited
- Some features depend on proper Python and Docker setup
- The current policy file is intentionally broad for demonstration purposes and should be tightened for real use

16. Security Notes
This project is meant for educational and testing use. It should not be treated as a complete security solution. In a real environment, you would need stronger controls, stronger monitoring, logging, incident response processes, and production-grade security tooling.

17. Future Improvements
Possible future improvements include:
- Integration with real packet capture tools
- More advanced attack simulation scenarios
- Better dashboard charts and reporting
- Improved machine learning models
- Integration with real-time log sources and SIEM platforms
- Stronger and more realistic OPA policies
- Support for multi-user or multi-host simulation

18. Conclusion
This project is a practical introduction to Zero Trust security, network monitoring, and basic threat detection. It is especially useful for learning, demonstrations, and early-stage research. Although it is not a replacement for enterprise security systems, it gives a clear and safe way to understand how modern security tools work together to protect networks.

19. Summary
In summary, this project provides:
- A simple educational environment
- A visual monitoring experience
- A basic Zero Trust model
- A threat-detection framework
- A foundation for further cybersecurity experimentation
'''

path = Path('ZeroTrust_Project_Documentation.docx')
doc = Document()
sections = doc.sections
for section in sections:
    section.top_margin = Inches(0.6)
    section.bottom_margin = Inches(0.6)
    section.left_margin = Inches(0.7)
    section.right_margin = Inches(0.7)

style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)

paragraph = doc.add_paragraph()
paragraph.alignment = 1
run = paragraph.add_run('Zero Trust Network Security Simulator')
run.bold = True
run.font.size = Pt(18)

for line in content.splitlines():
    if not line.strip():
        doc.add_paragraph()
        continue
    if line.startswith(('1. ', '2. ', '3. ', '4. ', '5. ', '6. ', '7. ', '8. ', '9. ', '10. ', '11. ', '12. ', '13. ', '14. ', '15. ', '16. ', '17. ', '18. ', '19. ')):
        p = doc.add_paragraph()
        p.add_run(line).bold = True
    elif line.startswith('- '):
        p = doc.add_paragraph()
        p.add_run(line)
        p.style = 'List Bullet'
    else:
        p = doc.add_paragraph()
        p.add_run(line)

doc.save(path)
print(path)

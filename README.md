# ⚙️ IMMORTAL DATA CORE

> A Python-based foundational data system for a future cybersecurity AI agent.

**IMMORTAL DATA CORE** is a beginner Python project designed to form the foundation of the IMMORTAL cybersecurity agent. It organizes agent configuration, tool states, operational modes and IP data using Python data structures.

This project is part of my journey to build an AI-powered cybersecurity agent while learning Python and automation.

---

## 🚀 Features

- **Agent Configuration** – Stores the agent's name, version and system status.
- **Tool Registry** – Maintains a list of tools with their descriptions and enabled/disabled states.
- **Tool Status Monitor** – Displays the current status of registered tools.
- **Operational Modes** – Stores predefined modes using tuples.
- **IP Set Analysis** – Compares discovered IP addresses against authorized IP addresses.
- **Interactive Menu** – Provides a menu-driven interface to interact with the system.
- **Modular Functions** – Separates functionality into reusable Python functions.

---

## 🧠 Python Concepts Used

- Variables and data types
- Lists
- Dictionaries
- Tuples
- Sets
- Nested data structures
- Functions
- `for` loops
- `while` loops
- Conditional statements
- Set operations:
  - Union
  - Intersection
  - Difference
  - Symmetric difference
- Menu-driven programming

---

## 🔍 IP Analysis Logic

The system compares two sets of IP addresses:

| Analysis | Operation | Purpose |
|---|---|---|
| Shared IPs | `&` | Finds IPs present in both sets |
| Discovered but unauthorized | `-` | Identifies discovered IPs absent from the authorization set |
| Authorized but not discovered | `-` | Identifies authorized IPs absent from the discovered set |

---

## 🛠️ Tools Registered

| Tool | Description | Status |
|---|---|---|
| Port Scanner | Analyzes ports | Enabled |
| File Reader | Reads files for suspicious indicators | Disabled |
| Firewall | Intended to handle suspicious IPs | Enabled |

*These are registry entries only. The tools themselves are not yet implemented.*

---

## 📂 Project Structure

```text
IMMORTAL-DATA-CORE/
│
├── immortal_data_core.py
└── README.md
```

---

## ▶️ Running the Project

### Requirements
- Python 3.x

### Execution

```bash
python main.py
```

---

## 🎯 Project Goal

This project represents an early development milestone toward building **IMMORTAL**, a modular cybersecurity AI agent.

The long-term vision is to develop an agent capable of analyzing security-related data, operating through controlled tools, and assisting with defensive cybersecurity tasks within authorized environments.

---

## 📈 Development Journey

- [x] Python fundamentals
- [x] Data structures
- [x] Nested structures
- [x] Function-based organization
- [x] Tool registry foundation
- [x] Agent configuration
- [x] Basic IP set analysis
- [ ] Advanced function logic
- [ ] File handling
- [ ] JSON configuration
- [ ] Error handling
- [ ] Tool implementation
- [ ] AI integration

---

## ⚠️ Disclaimer

This project is an educational prototype. IP addresses used in the project are sample data. No real network scanning or firewall operations are performed.

---

**BUILD. EARN. EVOLVE.**

*One project at a time.*

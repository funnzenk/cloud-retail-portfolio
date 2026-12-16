# Lansing Tech Supply — Cloud Retail Storefront

An evolving full-stack e-commerce web application built as an ongoing portfolio project throughout the **Cloud Computing (Full-Stack - Java)** degree pathway at **Lansing Community College**.

Rather than building isolated class assignments, this repository tracks the iterative engineering of a single retail platform—progressing from static web design and Python object-oriented programming to dynamic JavaScript, automated QA testing, relational databases, Java Spring Boot microservices, and AWS cloud deployment.

---

## Project Architecture & Tech Stack

### Current Stack (Version 1.0 — Foundations)
* **Frontend:** Semantic HTML5, Responsive CSS3 (CSS Grid, Flexbox, Custom Properties)
* **Backend Logic:** Python 3 (Object-Oriented Programming, File I/O)
* **Data Layer:** Structured JSON mock inventory database (`data/inventory.json`)
* **Version Control:** Git & GitHub

### Planned Cloud & Full-Stack Expansion
* **Client-Side Interactivity:** Vanilla JavaScript (ES6+), DOM Manipulation, `localStorage` Cart State
* **Quality Assurance:** Python `pytest` / `unittest` suite, formal test plans, regression testing
* **Cloud Infrastructure (AWS):** Amazon S3 (static hosting), CloudFront (CDN), EC2 (compute), RDS (relational database)
* **Enterprise Backend:** Migration/expansion to Java & Spring Boot REST APIs

---

## Repository Structure

```text
cloud-retail-portfolio/
├── index.html                 # Semantic storefront & catalog UI
├── frontend/
│   ├── css/
│   │   └── styles.css         # Responsive layout & design tokens
│   └── js/
│       └── app.js             # Client-side interactivity (In Progress)
├── assets/
│   └── images/                # Product & architecture visuals
├── backend/
│   └── inventory_manager.py   # Python OOP inventory & order logic
├── data/
│   └── inventory.json         # Mock product database (SKUs, pricing, stock)
├── tests/
│   └── test_inventory.py      # Automated unit & edge-case tests
├── docs/
│   └── architecture.md        # System diagrams & semester design notes
├── .gitignore
└── README.md
```

---

## Semester Evolution Log

This project grows alongside my coursework at Lansing Community College:

* **Phase 1: Foundations (Completed — Fall 2026)**
  * *CITW 160 (Web Development HTML/CSS):* Built responsive storefront grid, accessible navigation, and product card components.
  * *CITP 110 (Intro to Programming - Python):* Designed OOP `Product` and `Inventory` classes to parse JSON data, calculate totals, and manage stock levels.
  * *CITI 100 (Intro to Artificial Intelligence):* Leveraged AI-assisted workflows for mock catalog generation and documented prompt engineering practices.

* **Phase 2: Interactivity, Testing & Cloud Basics (In Progress — Spring 2027)**
  * *CITW 165 (Web Development JavaScript):* Adding live search, category filtering, and persistent shopping cart state.
  * *CITP 140 (Software Testing):* Implementing automated unit tests, boundary checks, and formal QA documentation in `/tests`.
  * *CITO 100 (Cloud Computing Foundations):* Deploying the frontend to AWS S3 and documenting cloud architecture diagrams.
  * *CITS 125 (Computer Support / OS):* Configuring Linux server environments, permissions, and deployment scripts.

* **Phase 3: Enterprise Java & Cloud DevOps (Upcoming)**
  * Transitioning flat-file JSON storage to a normalized SQL database on **AWS RDS**.
  * Developing a **Java (Spring Boot)** REST API backend and automated **CI/CD** pipelines.

---

## Local Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/funnzenk/cloud-retail-portfolio.git
   cd cloud-retail-portfolio
   ```

2. **Preview the frontend:**
   Open `index.html` directly in any modern web browser, or run a local development server from the repository root:
   ```bash
   python -m http.server 8000
   ```
   Then visit `http://localhost:8000/` in your browser.

---

## License
This project is open-source and available under the [MIT License](LICENSE) for educational and portfolio purposes.

# System Architecture & Cloud Evolution

This document outlines the technical design of **Lansing Tech Supply** and tracks how the system evolves from a local, file-based prototype into a cloud-hosted, full-stack Java application on AWS.

---

## Phase 1: Local Foundations (Current — v1.0)

In Version 1.0, the application decouples presentation from business logic and data storage using a clean three-layer folder structure.

```mermaid
flowchart LR
    User([Browser / User]) --> HTML[Frontend: HTML5 & CSS3]
    Py[Backend: Python OOP] <-->|Read / Write| JSON[(data/inventory.json)]
    Py -.->|Generates / Validates| HTML
```

### Component Breakdown
* **Presentation Layer (`frontend/`):** Static, semantic HTML5 and responsive CSS3 grid layout. Designed to operate independently of the backend so it can be hosted as a static site without refactoring.
* **Application Logic (`backend/inventory_manager.py`):** Object-oriented Python (`Product`, `Inventory`, `Cart` classes) handling stock validation, subtotal/tax calculations, and inventory updates.
* **Data Persistence (`data/inventory.json`):** Flat-file JSON structured with relational-style primary keys (`product_id`) and unique identifiers (`sku`) to simplify future SQL migration.

---

## Phase 2: AWS Cloud & Interactive Client (Spring 2027 — v2.0)

Aligned with **CITW 165** (JavaScript), **CITO 100** (Cloud Foundations), **CITP 140** (Software Testing), and **CITS 125** (OS/System Admin), Version 2.0 introduces client-side state and initial AWS cloud hosting.

```mermaid
flowchart TD
    Client([Customer Browser]) --> CF[Amazon CloudFront CDN]
    CF --> S3[Amazon S3 Static Hosting\nHTML / CSS / JS]
    S3 <-->|Fetch Inventory| Data[inventory.json / API]
    Client <-->|Cart Persistence| LS[(Browser localStorage)]
    
    subgraph QA & Deployment
        GH[GitHub Repository] -->|pytest / unittest| Test[Automated Test Suite]
        Test -->|Verified Build| S3
    end
```

### Architectural Upgrades
* **Static Cloud Hosting (Amazon S3 + CloudFront):** Moving `frontend/` to an S3 bucket configured for static web hosting, paired with CloudFront for HTTPS and low-latency edge caching.
* **Client-Side State (JavaScript ES6+):** Dynamic DOM rendering of product cards, live SKU/category filtering, and persistent shopping cart state via `localStorage`.
* **Quality Assurance Gate (`tests/`):** Automated unit and boundary tests verifying pricing math, Michigan sales tax (6%), and out-of-stock prevention before deployment.
* **Linux Server Administration (EC2):** Optional deployment of Python backend scripts onto an Amazon EC2 Linux instance with configured security groups and least-privilege IAM roles.

---

## Phase 3: Enterprise Java & Relational Database (Future — v3.0)

Aligned with upcoming **Java Full-Stack** and **Database** coursework, the flat-file JSON layer and Python prototype transition into a production-style n-tier cloud architecture.

```mermaid
flowchart LR
    User([Customer Browser]) --> S3[AWS S3 + CloudFront\nFrontend UI]
    S3 <-->|REST API / JSON| EC2[AWS EC2 / Elastic Beanstalk\nJava Spring Boot API]
    EC2 <-->|JDBC / JPA| RDS[(AWS RDS\nPostgreSQL / MySQL)]
```

### Target Database Schema (Relational Migration)
When migrating from `data/inventory.json` to **AWS RDS**, the data normalizes into three core tables:

1. **`products`**: `product_id (PK)`, `sku (UNIQUE)`, `name`, `category`, `price`, `stock_quantity`, `description`, `image_url`
2. **`orders`**: `order_id (PK)`, `order_date`, `subtotal`, `tax_amount`, `total_amount`, `status`
3. **`order_items`**: `order_item_id (PK)`, `order_id (FK)`, `product_id (FK)`, `quantity`, `unit_price`

---

## Architectural Decision Log

| Date | Decision | Rationale |
| :--- | :--- | :--- |
| **Dec 2026** | Use relational field names (`product_id`, `sku`) inside `inventory.json` | Prevents having to rewrite frontend rendering logic when migrating from JSON to SQL in Phase 3. |
| **Dec 2026** | Separate `frontend/` from `backend/` at root level | Allows `frontend/` to deploy directly to AWS S3 static hosting without exposing backend scripts or test files. |
| **Dec 2026** | Standardize on vanilla HTML/CSS/JS before frameworks | Reinforces core DOM and HTTP fundamentals from CITW 160/165 prior to introducing backend Java APIs. |

# ERP Purchase Order Management System

A professional ERP-style Purchase Order (PO) Management System built with a FastAPI backend and a responsive Vanilla JavaScript/Bootstrap frontend.

## Features

- **Vendor Management**: CRUD operations for managing suppliers.
- **Product Management**: CRUD operations with **AI-powered description generation**.
- **Purchase Order System**: 
  - Dynamic UI for adding multiple product rows.
  - Real-time calculation of subtotal, tax (5%), and total.
  - Reference number auto-generation.
- **Authentication**: JWT-based authentication with mock OAuth integration (Google/Microsoft).
- **AI Integration**: Simulated Gemini/OpenAI integration for product descriptions, with **MongoDB logging** for audit trails.
- **Real-time Notifications**: **Node.js microservice** that pushes real-time alerts via WebSockets when new POs are created.
- **Responsive & Premium Design**: Clean UI built with Bootstrap 5, featuring **glassmorphism**, modern gradients, and micro-animations.

## Tech Stack

- **Backend (Python)**: FastAPI, SQLAlchemy ORM, Pydantic, PostgreSQL, Motor (MongoDB driver).
- **Frontend**: HTML5, CSS3, Vanilla JavaScript, Bootstrap 5, Socket.io-client.
- **Microservices**: Node.js (Express + Socket.io) for real-time notifications.
- **Databases**: PostgreSQL (Relational) and MongoDB (NoSQL logging).

## Database Design

The system uses a hybrid database approach:
- **PostgreSQL**: Relational schema for core business data (`vendors`, `products`, `purchase_orders`, `purchase_order_items`).
- **MongoDB**: NoSQL collection (`ai_logs`) for storing raw AI generation payloads and audit logs.

## How to Run Locally

### 1. Prerequisites
- Python 3.8+
- Node.js & NPM
- PostgreSQL & MongoDB

### 2. Backend Setup
1. Navigate to the `backend` folder:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```

### 3. Notification Service (Bonus)
1. Navigate to the `notifications` folder:
   ```bash
   cd notifications
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the service:
   ```bash
   node index.js
   ```

### 4. Database Setup
1. Create a database named `erp_po_system` in PostgreSQL.
2. Tables are auto-created by SQLAlchemy on first run.

### 5. Frontend Setup
1. Open `frontend/index.html` via a local server.
2. **Login Credentials**: 
   - Username: `admin` | Password: `password123`

## Business Logic: Tax Calculation

The system implements the following logic for PO totals:
1. `Subtotal = sum(item_quantity * item_unit_price)`
2. `Tax Amount = Subtotal * 0.05` (5% flat tax)
3. `Total Amount = Subtotal + Tax Amount`

This logic is implemented both in the frontend for real-time display and in the backend for data integrity.

---
Developed as a technical assignment for IV INNOVATIONS PRIVATE LIMITED.

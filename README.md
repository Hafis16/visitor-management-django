# Visitor Log Management API

Backend system to manage visitors entering an office.

## Features
- **Visitors**: Name, Phone, Purpose.
- **Check-in**: Auto-timestamps entry.
- **Check-out**: Timestamp exit.
- **Listing**: Active visitors, filter by date.
- **Constraints**: Unique phone number for active visits.

## Quick Start

1. **Install Dependencies**:
   ```bash
   pip install django djangorestframework
   ```

2. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

3. **Run Server**:
   ```bash
   python manage.py runserver
   ```

4. **Access API**:
   Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser. It will redirect to the API list.

## API Endpoints
- `GET /api/visitors/`: List all visitors.
- `POST /api/visitors/`: Check-in a visitor.
- `GET /api/visitors/active/`: List currently active visitors.
- `POST /api/visitors/{id}/checkout/`: Check-out a visitor.

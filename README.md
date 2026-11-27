# Vendor Management & Performance API

A backend REST API for managing enterprise vendors, tracking vendor performance, and automatically calculating vendor risk based on operational performance metrics.

This project was built as a hands-on **Forward Deployed Engineering portfolio project**, focused on translating an enterprise vendor-management problem into a working software solution.

## Features

### Vendor Management

- Create new vendors
- Retrieve all vendors
- Retrieve a vendor by ID
- Update vendor information
- Delete vendors
- Persistent database storage
- 404 handling for missing vendors

### Vendor Performance

Record vendor performance across:

- On-time delivery
- Quality
- Response
- Cost performance

The application automatically calculates:

- Overall vendor performance score
- Vendor risk classification

Risk levels:

- **Low Risk:** Overall score ≥ 80
- **Medium Risk:** Overall score ≥ 60 and < 80
- **High Risk:** Overall score < 60

## Performance Scoring

The project currently uses the following configurable scoring model:

**Overall Score = Delivery × 35% + Quality × 30% + Response × 20% + Cost × 15%**

The weighting is a project-defined business rule designed to demonstrate how operational requirements can be translated into application logic.

## Tech Stack

- **Python**
- **FastAPI**
- **SQLAlchemy**
- **SQLite**
- **Pydantic**
- **REST APIs**
- **Swagger / OpenAPI**
- **Uvicorn**
- **Git / GitHub**

## Architecture

The application follows a simple layered flow:

**Client / Swagger UI**

↓

**FastAPI REST API**

↓

**Pydantic Validation**

↓

**Application & Performance-Scoring Logic**

↓

**SQLAlchemy ORM**

↓

**SQLite Database**

## API Endpoints

### Application

**GET /**  
Checks whether the API is running.

### Vendors

**POST /vendors**  
Creates a new vendor.

**GET /vendors**  
Returns all vendors.

**GET /vendors/{vendor_id}**  
Returns a specific vendor.

**PUT /vendors/{vendor_id}**  
Updates an existing vendor.

**DELETE /vendors/{vendor_id}**  
Deletes a vendor.

### Vendor Performance

**POST /vendors/{vendor_id}/performance**  
Records performance metrics and automatically calculates the overall score and risk level.

**GET /vendors/{vendor_id}/performance**  
Returns stored performance records for a vendor.

## Example Vendor

```json
{
  "name": "CloudNova Systems",
  "category": "Cloud Services",
  "email": "contact@cloudnova.example",
  "country": "India",
  "rating": 4.9
}
```

The example data in this repository is synthetic and is used only to demonstrate the API.

## Example Performance Request

```json
{
  "on_time_delivery": 92,
  "quality_score": 88,
  "response_score": 85,
  "cost_score": 80
}
```

Using the current scoring logic, the API calculates an overall score and assigns a corresponding risk level automatically.

## Project Structure

```text
vendor-management-api/
├── main.py
├── database.py
├── models.py
├── requirements.txt
├── README.md
└── .gitignore
```

The local SQLite database file is excluded from source control.

## Running the Project Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd vendor-management-api
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Start the API

```bash
python -m uvicorn main:app --reload
```

### 4. Open Swagger

After the server starts, open:

`http://127.0.0.1:8000/docs`

Swagger provides an interactive interface for testing each REST endpoint.

## Engineering Concepts Demonstrated

This project demonstrates hands-on practice with:

- Python backend development
- REST API design
- CRUD operations
- Request and response handling
- Data validation
- Database modeling
- ORM-based database access
- Persistent storage
- Business-rule implementation
- HTTP error handling
- API documentation
- Vendor performance analytics
- Risk classification
- Modular application structure

## Problem-Solving Approach

The project started with a simple business problem:

**How can an organization centrally manage vendors while consistently evaluating supplier performance and risk?**

The solution converts that problem into an API-driven workflow where vendor information is persisted in a database and operational performance metrics are converted into standardized scores.

This demonstrates the type of workflow central to forward deployed engineering:

**Understand the problem → define requirements → design the solution → implement the system → validate the result.**

## Future Enhancements

Planned enhancements include:

- PostgreSQL support
- Advanced request validation
- Automated API testing
- Vendor search and filtering
- Authentication and authorization
- AI-generated vendor insights
- Frontend dashboard
- Cloud deployment
- Logging and monitoring

## Author

**Srujana Kothakonda**

Forward Deployed Engineer Candidate

GitHub: https://github.com/srujanakothakonda-blip
LinkedIn: https://www.linkedin.com/in/srujana-tech/
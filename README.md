# Cafe API Project

## Overview
This project is my first REST API, built to manage and serve data about cafes. It provides endpoints for retrieving, searching, adding, and updating cafe information. The API is designed for learning and practical experience with backend development, database integration, and RESTful principles.

## Scope & Requirements
- Build a REST API using Flask and SQLAlchemy
- Store cafe data in a SQLite database
- Support CRUD operations (Create, Read, Update)
- Enable flexible searching via query parameters
- Return data in JSON format for easy frontend integration

## Tools Used
- **Python**: Main programming language
- **Flask**: Web framework for building the API
- **SQLAlchemy**: ORM for database management
- **SQLite**: Lightweight database for local development
- **Postman**: For testing API endpoints

## What I Have Learned
- Setting up a Flask application and connecting it to a database
- Designing and creating database models with SQLAlchemy
- Implementing RESTful routes and handling HTTP methods (GET, POST, PATCH)
- Serializing SQLAlchemy models to JSON
- Using query parameters for flexible search functionality
- Error handling and response formatting
- Testing endpoints with Postman and debugging issues

## Trials, Errors & Obstacles Overcome
- Understanding the difference between various HTTP methods and when to use them
- Learning how to filter and search using SQLAlchemy queries
- Debugging issues with model serialization and custom methods
- Handling PATCH requests and updating specific fields
- Managing database sessions and committing changes safely
- Correctly parsing query parameters and form data
- Ensuring robust error handling for missing or invalid data

## Why This Project Matters
This project marks my first step into backend development and API design. It has helped me understand the fundamentals of REST, database integration, and web service architecture. The challenges faced and solved during development have strengthened my problem-solving skills and confidence as a developer.

## How to Use
1. Install dependencies:
   ```
   python -m pip install -r requirements.txt
   ```
2. Run the Flask server:
   ```
   python main.py
   ```
3. Test endpoints using Postman or your browser.

## Endpoints
- `GET /all` - Retrieve all cafes (optionally filter by location)
- `GET /search` - Search cafes by any field using query parameters
- `POST /add` - Add a new cafe
- `PATCH /update-price/<cafe_id>` - Update the coffee price for a cafe

---

**This is the first REST API I have ever built.**

I hope you find it useful and inspiring for your own learning journey!

## CS348 Project - Job Application Tracker

## Database Design

This project uses a relational PostgreSQL database hosted on Supabase with three tables

### Companies
- id: BIGINT, Primary Key
- name: TEXT, UNIQUE, NOT NULL

### Statuses
- id: BIGINT, Primary Key
- name: TEXT, UNIQUE, NOT NULL

### Applications
- id: BIGINT, Primary Key
- company_id: BIGINT, Foreign Key referencing companies(id)
- status_id: BIGINT, Foreign Key referencing statuses(id)
- position: TEXT, NOT NULL
- application_date: DATE, NOT NULL

### Relationships

Companies 1 ---- many Applications

Statuses 1 ---- many Applications

## Requirement 1

Users can add, update, and delete job applications through the web interface

## Requirement 2

Users can generate reports and filter applications by company, status, start date, and end date

The company and status dropdowns are filled using data from the database instead of being hardcoded in the HTML

## Stage 3

For Stage 3, I changed the database from local SQLite to PostgreSQL hosted on Supabase so the database could be deployed online

The Flask application is deployed on Render and connects to Supabase using a database connection string stored as an environment variable

### SQL Injection Protection

The application protects against SQL injection by using parameterized SQL queries with `%s` placeholders through psycopg2

User input is passed separately from the SQL statement instead of being directly added into the SQL string

I use parameterized queries for INSERT, UPDATE, DELETE, lookup, and report queries

The report builds its query using fixed SQL conditions depending on the filters selected by the user, while the actual user values are stored separately in a parameters list

### Indexes

The applications table has three indexes

1. `idx_applications_company_status_date`
    - Uses company_id, status_id, and application_date
    - Helps with reports filtered by company, status, and date

2. `idx_applications_status_date`
    - Uses status_id and application_date
    - Helps with reports filtered by status and date when a company is not selected

3. `idx_applications_date`
    - Uses application_date
    - Helps with date range filters and sorting applications by date

I chose these indexes because company, status, and application date are the main fields used in the report filters

### Transactions and Concurrency

Each Flask request creates its own PostgreSQL database connection

The database connection uses the `SERIALIZABLE` isolation level with autocommit turned off

Insert, update, and delete operations run inside database transactions

If an operation works, `commit()` saves the changes

If a database error occurs, `rollback()` reverses the transaction

Using the SERIALIZABLE isolation level helps prevent concurrent transactions from producing inconsistent results

If two transactions conflict, PostgreSQL can reject one transaction instead of allowing a result that could not have occurred if the transactions were executed one at a time

### Cloud Deployment

The PostgreSQL database is hosted on Supabase

The Flask application is hosted on Render

The database connection string is stored in Render as the `DATABASE_URL` environment variable instead of being stored directly in the source code

Live application:

https://cs348-jobtracker.onrender.com

## AI Usage

### AI Tool Used

ChatGPT

### Tasks Assisted With
- Flask code and debugging
- Some SQL database design and queries
- HTML templates
- Index design
- SQL injection explanation
- Transaction and concurrency explanation
- PostgreSQL and cloud deployment setup

### Verification

I reviewed the generated code and made changes when needed

I tested the deployed application by adding, editing, and deleting applications

I tested the report filters and verified that changes to the database appeared in the reports

I also checked the database indexes and confirmed that the application successfully connects to the hosted PostgreSQL database

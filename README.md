# CS348 Project - Job Application Tracker

## Database Design

This project uses a relational SQLite database with three tables

### Companies
- id: INTEGER, Primary Key
- name: TEXT, UNIQUE, NOT NULL

### Statuses
- id: INTEGER, Primary Key
- name: TEXT, UNIQUE, NOT NULL

### Applications
- id: INTEGER, Primary Key
- company_id: INTEGER, Foreign Key referencing companies(id)
- status_id: INTEGER, Foreign Key referencing statuses(id)
- position: TEXT, NOT NULL
- application_date: TEXT, NOT NULL

### Relationships

Companies 1 ---- many Applications

Statuses 1 ---- many Applications

## Requirement 1

Users can add, update, and delete job applications through the web interface

## Requirement 2

Users can generate reports and filter applications by company, status, start date, and end date

The company and status dropdowns are filled using data from the database instead of being hardcoded in the HTML

## Stage 3

### SQL Injection Protection

The application protects against SQL injection by using parameterized SQL queries with question mark placeholders

User input is passed separately from the SQL statement instead of being directly added into the SQL string

I use this method for INSERT, UPDATE, DELETE, lookup, and report queries

The report adds fixed SQL conditions depending on which filters the user selects, but the actual user values are still passed through placeholders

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

Insert, update, and delete operations use explicit transactions

`BEGIN IMMEDIATE` starts the write transaction

If the operation works, `commit()` saves the changes

If there is a database error, `rollback()` reverses the changes

SQLite only allows one writer at a time, so `BEGIN IMMEDIATE` starts the write transaction before the database is changed

I also use a five second timeout so another writer can wait for the current transaction to finish instead of immediately failing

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

### Verification

I reviewed the code and tested the application locally

I tested insert, update, delete, reports, database indexes, commits, and the rest of the application behavior

I checked that the results matched the changes I expected to see in the database
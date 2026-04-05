\# Zorvyn Financial Dashboard Backend Assignment



\## Project Overview

This project is a Django + Django REST Framework based Financial Dashboard system designed to manage financial records and provide dashboard-level business insights.



The system includes:

\- role-based authentication

\- CRUD operations for financial records

\- dashboard summary APIs

\- filtering

\- admin user management

\- frontend integration using Django templates



\---



\## Tech Stack

\- Python

\- Django

\- Django REST Framework

\- JWT Authentication

\- SQLite

\- Matplotlib

\- Django Templates



\---



\## Features Implemented



\### Authentication \& Access Control

\- Custom User Model

\- Roles:

&#x20; - Admin

&#x20; - Analyst

&#x20; - Viewer

\- JWT authentication

\- Active / inactive user login control

\- Role-based UI and backend access control



\### Financial Record Management

\- Create records

\- View records

\- Update records

\- Delete records

\- Filter records by:

&#x20; - type

&#x20; - category

&#x20; - date



\### Dashboard Summary

\- Total income

\- Total expenses

\- Net balance

\- Recent activity

\- Category-wise totals

\- Monthly trends

\- Graphical insight



\### Admin Management

\- View all users

\- Assign roles

\- Activate / deactivate users

\- Update status from frontend



\---



\## Assumptions Made

The following assumptions were considered while designing the project:



1\. A newly registered user is assigned the default role of `viewer`

2\. Only `admin` users can manage user roles and account status

3\. `viewer` users can access only the dashboard page

4\. `analyst` users can access records and insights but cannot manage users

5\. Inactive users are restricted from logging in

6\. Financial records are globally visible to authorized roles for assignment simplicity

7\. Filtering supports independent as well as combined filters



\---



\## Backend Structure

\- `users app` → authentication, custom user model, roles

\- `records app` → financial records, dashboard logic, filtering, CRUD

\- `templates` → frontend pages



\---



\## Test Login Credentials



\### Admin

Username: `admin`

Password: `admin123`



\### Analyst

Username: `analyst`

Password: `akshata77`



\### Viewer

Username: `user`

Password: `akshata@78`



These credentials can be used directly to access and evaluate the system.



\---



\## How to Run

```bash

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver


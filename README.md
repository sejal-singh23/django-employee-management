# Employee Management System

A role-based Employee Management System designed to manage employee records, organizational hierarchy, attendance, leave requests, payroll, and employee documents through a centralized platform.
Name for the app/platform may/may not be decided later.

[Project and Learning Journey](https://youtube.com/playlist?list=PLDYUiWHCXfWs&si=F5nWX8qP0oAEfGV2)

## Core Features
### 1. Employee Management
- CRUD operations for records of employee, departments and roles.
- Employee profiles containing personal and professional information.
- Department and role management.
- Self-referencing employee relationship to establish manager-subordinate hierarchy.
- Assign employees to managers and departments.

### 2. Authentication and Authorization
- User login and authentication.
- Secure password hashing.
- Role-Based Access Control (RBAC).
- Access permissions based on organizational hierarchy:
  - **Admin / HR:** Full access to employee and organizational records.
  - **Manager:** Access to their own account and assigned team members.
  - **Employee:** Access restricted to their own records.

### 3. Search and Data Management
- Search employees and other resources.
- Filtering and sorting of records.
- Pagination for efficient data retrieval.
- Optimized resource access and database queries.

### 4. Attendance Management
- Employee check-in and check-out.
- Daily attendance tracking.
- Daily and monthly attendance summaries.
- Attendance history.

### 5. Leave Management
- Leave application and submission.
- Leave approval and rejection workflows.
- Leave history and status tracking.
- Leave balance management.

### 6. Payroll Management
- Employee salary records.
- Monthly payroll processing.
- Payroll history.
- Monthly payslip generation.
- Transaction-based payroll operations to maintain data consistency.

### 7. Document Management
- Employee document uploads and storage.
- Support for identity and verification documents, including:
  - Aadhaar Card
  - PAN Card
  - Other employment and verification documents.
- Document access restricted according to user permissions.

## Engineering Features

### 1. Audit Logging
- Record important create, update, and delete operations.
- Track the user responsible for each modification.
- Maintain timestamps and relevant change information.
- Maintain an audit trail for sensitive operations.

### 2. Validation and Error Handling
- Unique email validation.
- Required field validation.
- Date and business-rule validation.
- Centralized exception handling.
- Consistent API error responses.

### 3. Database Transactions
- ACID-compliant transaction management.
- Ensure consistency during payroll processing.
- Handle related database operations atomically.
- Rollback operations when failures occur.

### 4. RESTful API Architecture
- Well-structured REST API endpoints.
- Consistent HTTP methods and status codes.
- Pagination, filtering, and sorting support.
- Separation of business logic and API controllers.

### 5. DTOs (Data Transfer Objects)
- Separate API request and response structures from database entities.
- Control which information is exposed through API responses.
- Validate incoming request data.
- Prevent unnecessary exposure of sensitive employee information.

### 6. API Documentation
- Interactive API documentation using Swagger / OpenAPI.
- Document endpoints, request parameters, response structures, and status codes.
- Support API testing and integration.

### 7. Testing
- Unit testing for business logic.
- Integration testing for API endpoints.
- Validation and exception-handling tests.
- Authentication and authorization tests.
- Database transaction testing.

## Project Scope
The main goal of the project is to learn :
- Components of Backend infrastructure
- Django framework of Python
- Git Collaboration and development in branches instead of direct pushing to main
- In future, going to change the database from `sqlite3` to a `PostgreSQL`.

The application is currently in the Development Phase. The features listed above represent the proposed scope and may evolve during implementation.

The objective is to build a maintainable, secure, and scalable backend application while applying practical software engineering concepts, database design principles, and REST API development practices.

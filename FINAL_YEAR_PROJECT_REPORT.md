# DESIGN AND IMPLEMENTATION OF A SECURE AND SCALABLE E-LEARNING AND CERTIFICATION PLATFORM (EDULEARN)

---

### **A PROJECT REPORT**
*Submitted in partial fulfillment of the requirements for the award of the degree of*

#### **BACHELOR OF TECHNOLOGY / BACHELOR OF COMPUTER APPLICATIONS**
*in*
#### **COMPUTER SCIENCE AND ENGINEERING / INFORMATION TECHNOLOGY**

---

**Submitted By:**

| Student Name | Roll Number | Registration Number |
| :--- | :--- | :--- |
| **[YOUR FULL NAME]** | **[YOUR ROLL NO]** | **[YOUR REGISTRATION NO]** |

<br>

**Under the Guidance of:**  
**[NAME OF SUPERVISOR / GUIDE]**  
*[Designation, e.g., Assistant Professor / Associate Professor]*  
*Department of Computer Science & Engineering*  

<br>

---

### **DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING**
### **[NAME OF YOUR COLLEGE / INSTITUTION]**
*(Affiliated to [NAME OF YOUR AFFILIATING UNIVERSITY])*  
**[CITY, STATE - PIN CODE]**  
**ACADEMIC YEAR: 2025 – 2026**

---

<div style="page-break-after: always;"></div>

## CERTIFICATE OF APPROVAL

This is to certify that the project report entitled **"DESIGN AND IMPLEMENTATION OF A SECURE AND SCALABLE E-LEARNING AND CERTIFICATION PLATFORM (EDULEARN)"** submitted by **[YOUR FULL NAME]** (Roll No: **[YOUR ROLL NO]**, Reg. No: **[YOUR REGISTRATION NO]**) in partial fulfillment of the requirements for the award of the degree of **[Bachelor of Technology / Master of Computer Applications / Bachelor of Computer Applications]** in **Computer Science and Engineering** to **[NAME OF YOUR COLLEGE / INSTITUTION]**, affiliated to **[NAME OF YOUR UNIVERSITY]**, is an authentic record of bonafide project work carried out under my supervision and guidance.

To the best of my knowledge, the matter embodied in this report has not been submitted to any other University or Institute for the award of any degree or diploma.

<br><br><br>

--------------------------------------------- &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ---------------------------------------------  
**[NAME OF SUPERVISOR / GUIDE]** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **[NAME OF HEAD OF DEPARTMENT]**  
Project Supervisor &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Head of Department  
Department of Computer Science & Engg. &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Department of Computer Science & Engg.  
[Name of College] &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; [Name of College]  

<br><br>

**Seal of the Institution**

<br><br>

--------------------------------------------- &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ---------------------------------------------  
**INTERNAL EXAMINER** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **EXTERNAL EXAMINER**  
Date: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Date:  

---

<div style="page-break-after: always;"></div>

## DECLARATION

I, **[YOUR FULL NAME]**, hereby declare that the project entitled **"DESIGN AND IMPLEMENTATION OF A SECURE AND SCALABLE E-LEARNING AND CERTIFICATION PLATFORM (EDULEARN)"** is an authentic piece of work carried out by me under the supervision of **[NAME OF SUPERVISOR / GUIDE]**, Department of Computer Science and Engineering, **[NAME OF YOUR COLLEGE / INSTITUTION]**.

I further declare that this report has not been submitted previously to any other university or institute for any degree, diploma, or fellowship. The literature and materials obtained from other sources have been duly cited and acknowledged.

<br><br>
**Date:** [Date of Submission]  
**Place:** [City Name]  

<br><br>
_____________________________________  
**[YOUR FULL NAME]**  
Roll Number: **[YOUR ROLL NO]**  
Registration Number: **[YOUR REGISTRATION NO]**  
Department of Computer Science & Engineering  
[Name of Your College]  

---

<div style="page-break-after: always;"></div>

## ACKNOWLEDGEMENT

The satisfaction that accompanies the successful completion of this project would be incomplete without expressing my heartfelt gratitude to all those who made it possible.

First and foremost, I would like to express my sincere gratitude and deep respect to my project guide, **[NAME OF SUPERVISOR / GUIDE]**, [Designation], Department of Computer Science and Engineering, for their invaluable guidance, constant motivation, constructive critiques, and continuous encouragement throughout the course of this project.

I extend my profound thanks to **[NAME OF HEAD OF DEPARTMENT]**, Head of the Department of Computer Science and Engineering, for providing excellent academic facilities, lab resources, and encouragement that fostered a productive environment.

I also express my heartfelt appreciation to our respected Principal, **[NAME OF PRINCIPAL]**, **[NAME OF YOUR COLLEGE / INSTITUTION]**, for his/her patronizing support and for granting permission to utilize college infrastructure.

I am thankful to all faculty members, technical laboratory assistants, and staff of the Department of Computer Science and Engineering for their generous cooperation and assistance whenever needed.

Lastly, I owe an immense debt of gratitude to my family and friends for their unending moral support, patience, and encouragement during difficult phases of this endeavor.

<br><br>
**[YOUR FULL NAME]**  
Roll No: [YOUR ROLL NO]  

---

<div style="page-break-after: always;"></div>

## ABSTRACT

The rapid democratization of digital education has necessitated robust, scalable, and responsive web platforms capable of delivering pedagogical content, evaluating student aptitude, and issuing verifiable credentials. Traditional Learning Management Systems (LMS) often suffer from rigid monolithic architectures, resource-heavy streaming bottlenecks, complex authentication barriers, and rudimentary assessment models lacking immediate credential validation.

This project presents the design and realization of **EduLearn**, a modern, full-stack Learning Management and Certification System built with **Django 5 (Python 3)**, **Bootstrap 5**, and a flexible database persistence layer supporting **MySQL / SQLite**. EduLearn implements a multi-tier **Model-View-Template (MVT)** architecture with Role-Based Access Control (RBAC) across three distinct user categories: **Students**, **Instructors**, and **Administrators**.

Key technical innovations implemented in EduLearn include:
1. **Dual-Channel Authentication Subsystem**: Accommodating both conventional credentials (with custom multi-field Email/Username validation) and modern passwordless OAuth 2.0 federation via **Google Firebase Authentication**, eliminating user on-boarding friction.
2. **HTTP Byte-Range Video Streaming Pipeline**: A custom server-side middleware supporting partial content responses (`HTTP 206 Partial Content`) to ensure smooth, low-latency video playback and seeking for local course lecture assets without requiring external CDN overhead.
3. **Comprehensive Assessment Engine**: Modular quizzes embedded across technical subjects (*Python Programming Bootcamp*, *Django Web Development*, and *Data Science*), featuring 30 structured, verified multiple-choice questions per domain (90+ total items) with automated scoring, instant feedback, and a calibrated 50% passing threshold.
4. **Verifiable EduLearn Certification Architecture**: Automated generation of digital Certificates of Completion upon passing academic assessments, featuring cryptographically pseudo-unique verification tokens (`EDU-XXXXXXXX`), persistent achievement tracking, and print-optimized responsive layouts for academic portfolios.

Empirical testing proves that EduLearn achieves high usability, sub-second response times, secure role isolation, and a smooth digital learning lifecycle suitable for modern educational institutions and self-paced professional academies.

**Keywords**: *Learning Management System, Django 5, Video Streaming, HTTP Range Requests, Role-Based Access Control, Firebase OAuth, Automated Assessment, Digital Certification.*

---

<div style="page-break-after: always;"></div>

## TABLE OF CONTENTS

| Chapter No. | Chapter Title | Page No. |
| :---: | :--- | :---: |
| | **Certificate of Approval** | ii |
| | **Declaration** | iii |
| | **Acknowledgement** | iv |
| | **Abstract** | v |
| | **List of Figures** | viii |
| | **List of Tables** | ix |
| | **List of Abbreviations** | x |
| **1** | **INTRODUCTION** | **1** |
| | 1.1 Background and Motivation | 1 |
| | 1.2 Problem Statement | 2 |
| | 1.3 Project Objectives | 3 |
| | 1.4 Scope and Deliverables | 4 |
| | 1.5 Organization of the Report | 5 |
| **2** | **LITERATURE REVIEW & FEASIBILITY STUDY** | **6** |
| | 2.1 Survey of Existing Systems | 6 |
| | 2.2 Critical Limitations of Contemporary LMS | 7 |
| | 2.3 Comparative Feature Matrix | 8 |
| | 2.4 Feasibility Study | 9 |
| | &nbsp;&nbsp;&nbsp;&nbsp;2.4.1 Technical Feasibility | 9 |
| | &nbsp;&nbsp;&nbsp;&nbsp;2.4.2 Operational Feasibility | 10 |
| | &nbsp;&nbsp;&nbsp;&nbsp;2.4.3 Economic Feasibility | 10 |
| **3** | **SYSTEM REQUIREMENTS SPECIFICATION (SRS)** | **11** |
| | 3.1 Hardware Requirements | 11 |
| | 3.2 Software Environment | 12 |
| | 3.3 Functional Requirements | 13 |
| | 3.4 Non-Functional Requirements | 15 |
| | 3.5 Actor Profiles & Role-Based Access Control (RBAC) | 16 |
| **4** | **SYSTEM DESIGN & ARCHITECTURE** | **18** |
| | 4.1 Architectural Pattern (MVT) | 18 |
| | 4.2 System Architecture Diagram | 19 |
| | 4.3 Database Design & Relational Schema | 21 |
| | 4.4 Data Flow Diagrams (DFD) | 24 |
| | &nbsp;&nbsp;&nbsp;&nbsp;4.4.1 Level-0 DFD (Context Diagram) | 24 |
| | &nbsp;&nbsp;&nbsp;&nbsp;4.4.2 Level-1 DFD (Decomposed System) | 25 |
| | 4.5 Use Case Diagrams | 26 |
| | 4.6 Sequence Diagrams | 28 |
| **5** | **MODULE IMPLEMENTATION & ALGORITHMS** | **30** |
| | 5.1 Dual-Channel Authentication Module | 30 |
| | 5.2 Course & Curriculum Delivery Engine | 32 |
| | 5.3 Custom HTTP Byte-Range Video Streaming Middleware | 34 |
| | 5.4 Automated Assessment & Evaluation Subsystem | 36 |
| | 5.5 EduLearn Verifiable Digital Certificate Engine | 39 |
| | 5.6 Interactive Student & Instructor Dashboards | 41 |
| **6** | **TESTING & QUALITY ASSURANCE** | **43** |
| | 6.1 Testing Methodology | 43 |
| | 6.2 Unit Testing & Integration Verification | 44 |
| | 6.3 Comprehensive Test Cases and Results | 45 |
| | 6.4 Security & Access Control Validation | 48 |
| **7** | **RESULTS AND DISCUSSION** | **50** |
| | 7.1 User Interface Walkthrough | 50 |
| | 7.2 Performance Analysis | 53 |
| | 7.3 Discussion of Results | 54 |
| **8** | **CONCLUSION & FUTURE WORK** | **55** |
| | 8.1 Summary of Completed Work | 55 |
| | 8.2 Limitations | 56 |
| | 8.3 Future Enhancements | 56 |
| | **REFERENCES** | **58** |
| | **APPENDIX: CORE CODE LISTINGS** | **60** |

---

<div style="page-break-after: always;"></div>

## LIST OF ABBREVIATIONS

| Abbreviation | Expansion |
| :--- | :--- |
| **API** | Application Programming Interface |
| **BCA** | Bachelor of Computer Applications |
| **B.Tech** | Bachelor of Technology |
| **CDN** | Content Delivery Network |
| **CRUD** | Create, Read, Update, Delete |
| **CSRF** | Cross-Site Request Forgery |
| **CSS** | Cascading Style Sheets |
| **DFD** | Data Flow Diagram |
| **DOM** | Document Object Model |
| **DRF** | Django REST Framework |
| **ER** | Entity-Relationship |
| **HTML** | HyperText Markup Language |
| **HTTP** | HyperText Transfer Protocol |
| **HTTPS** | HyperText Transfer Protocol Secure |
| **JSON** | JavaScript Object Notation |
| **LMS** | Learning Management System |
| **MCA** | Master of Computer Applications |
| **MCQ** | Multiple Choice Question |
| **MVT** | Model-View-Template |
| **MVC** | Model-View-Controller |
| **OAuth** | Open Authorization |
| **ORM** | Object-Relational Mapping |
| **RBAC** | Role-Based Access Control |
| **RDBMS** | Relational Database Management System |
| **REST** | Representational State Transfer |
| **SQL** | Structured Query Language |
| **SRS** | System Requirements Specification |
| **UI / UX** | User Interface / User Experience |
| **UUID** | Universally Unique Identifier |

---

<div style="page-break-after: always;"></div>

# CHAPTER 1: INTRODUCTION

## 1.1 Background and Motivation
Over the past decade, internet accessibility, mobile computing, and self-directed learning paradigms have revolutionized the global educational landscape. As learning moves beyond physical lecture halls, higher education institutions, corporate organizations, and independent bootcamps require modern digital infrastructures that deliver instructional material seamlessly.

A Learning Management System (LMS) serves as the digital backbone of contemporary instruction, orchestrating course delivery, student tracking, assessments, and certifications. However, many conventional enterprise systems (such as legacy Moodle configurations or proprietary closed-source platforms) present significant drawbacks:
* Cluttered, non-responsive user interfaces that hinder student engagement.
* High subscription and license fees that strain academic institutions.
* Complex sign-in flows leading to dropped engagement.
* Deficient multimedia delivery mechanisms that choke when attempting video seeking on self-hosted servers.
* Disjointed assessment tools that lack immediate, professional credentialing.

The **EduLearn Platform** was conceived to overcome these pain points by uniting industry-standard Python backend engineering with intuitive frontend principles. EduLearn provides an end-to-end educational environment where instructors can publish structured, modular curricula, and students can consume streaming media, assess their comprehension through rigorous examinations, and earn verifiable completion credentials.

## 1.2 Problem Statement
Developing a full-scale web-based LMS presents multiple engineering challenges:
1. **Authentication Friction**: Students often abandon platforms that enforce rigid, multi-step email verification while neglecting modern identity providers such as Google single-sign-on (SSO).
2. **Media Delivery Bottlenecks**: Standard web servers stream static video files as monolithic downloads. When a user seeks to the 15th minute of an hour-long video, browsers that do not receive partial content headers (`HTTP 206`) hang or fail, drastically degrading user experience.
3. **Rigid Evaluation Models**: Many existing test frameworks either lack comprehensive question banks or implement arbitrary passing standards that do not reflect practical collegiate grading criteria.
4. **Credential Verification Gap**: Standard LMS implementations generate static images or simple congratulatory text that students cannot independently share, verify, or download as official academic certificates.

## 1.3 Project Objectives
The overarching aim of this project is to develop and evaluate **EduLearn**, a resilient, role-governed web application. The specific technical objectives are:
1. To engineer a secure **Role-Based Access Control (RBAC)** architecture supporting three distinct user profiles: Student, Instructor, and Administrator.
2. To build a **hybrid authentication pipeline** that accommodates both direct Email/Username authentication and Google Firebase OAuth 2.0 single-sign-on.
3. To implement an efficient **HTTP Byte-Range Video Streaming Engine** that permits smooth, real-time video seeking across high-definition lecture assets without dedicated commercial streaming servers.
4. To curate and integrate **at least 30 verified multiple-choice examination questions** across each core subject (*Complete Python Programming Bootcamp*, *Django Web Development*, and *Data Science with Python*), totaling 90+ questions, governed by a standardized 50% passing threshold.
5. To design an automated **Certificate Generation & Verification Engine** that produces unique, printable, and verifiable digital certificates upon passing course quizzes.
6. To construct unified **Analytics Dashboards** that track enrollment status, percentage completion, assessment history, and earned certificates in real time.

## 1.4 Scope and Deliverables
The scope of the EduLearn project includes:
* **Core Web Portal**: Landing page, course discovery, catalog filters, and detailed syllabus previews.
* **Student Learning Suite**: Video player interface, dynamic lesson navigation, resource download area, and completion tracking.
* **Examination Subsystem**: Timed/untimed quiz interface with instant answer validation, scoring, and review.
* **Credentialing Module**: Printable, high-fidelity certificate view with verified token verification.
* **Instructor Management Suite**: Course creation wizard, module/lesson authoring, and quiz formulation.
* **Administrative Interface**: Django Admin integration for overall system monitoring.

---

<div style="page-break-after: always;"></div>

# CHAPTER 2: LITERATURE REVIEW & FEASIBILITY STUDY

## 2.1 Survey of Existing Systems
In the contemporary market, digital learning platforms generally fall into two broad categories:

1. **Commercial Massive Open Online Course (MOOC) Platforms** (e.g., Coursera, Udemy, edX):
   * *Strengths*: Highly polished user interfaces, large catalogs, mobile applications, reliable cloud video streaming.
   * *Weaknesses*: High subscription or per-course costs, closed ecosystems, lack of institutional control over student data, and limited customization for college curriculums.

2. **Open-Source Learning Management Systems** (e.g., Moodle, Canvas LMS, Open edX):
   * *Strengths*: Highly extensible, open-source codebase, rich plugin ecosystems.
   * *Weaknesses*: Complex deployment pipelines requiring dedicated server administrators, steep learning curves for both students and instructors, heavy server resource requirements (PHP/Ruby/Python stacks), and dated default UI templates.

## 2.2 Comparative Feature Matrix

| Feature | Legacy Moodle | Commercial MOOC (Udemy) | **Proposed EduLearn Platform** |
| :--- | :---: | :---: | :---: |
| **Open Source & Extensible** | Yes | No | **Yes (Django 5 Python)** |
| **Dual Auth (Email + Google SSO)** | Requires complex plugins | Yes | **Built-in Native Support** |
| **Built-in HTTP Range Video Streaming** | Requires external CDN setup | Proprietary HLS | **Custom Native Middleware** |
| **Automated Instant Certification** | Plugin-dependent | Paid certificates | **Built-in Verifiable Token Engine** |
| **Lightweight Modern UI** | Moderate (PHP-based) | High | **High (Bootstrap 5 & CSS3)** |
| **Deployment Complexity** | High | Managed SaaS | **Low (Docker / SQLite / MySQL)** |
| **Zero-Cost Operation for Colleges** | Moderate server costs | High per-seat licensing | **100% Free & Open-Source** |

## 2.3 Feasibility Study

### 2.3.1 Technical Feasibility
The platform leverages **Python 3.14 / Django 5.1**, one of the most mature, secure, and well-documented web application frameworks in existence. Python's clean syntax and Django's "batteries-included" philosophy provide built-in object-relational mapping (ORM), automated database migrations, session security, and CSRF protection. Frontend technologies (HTML5, Bootstrap 5, vanilla modern JavaScript) are universally supported across all modern web browsers without requiring heavy build steps. Thus, the project is technically feasible.

### 2.3.2 Operational Feasibility
EduLearn is architected with extreme usability in mind. The interface follows intuitive navigation patterns familiar to anyone who has used modern consumer web applications. Instructors can manage courses through straightforward forms, while students can browse, enroll, stream video lectures, take quizzes, and retrieve certificates with single clicks. No special technical training is required for end-users.

### 2.3.3 Economic Feasibility
The entire technology stack consists of free, open-source software (FOSS). There are zero licensing fees for Python, Django, SQLite, MySQL, or Bootstrap. Development and testing were executed on standard commodity hardware. In production, the system can run on affordable cloud virtual machines (e.g., AWS EC2, DigitalOcean, or institutional campus servers), making it economically viable.

---

<div style="page-break-after: always;"></div>

# CHAPTER 3: SYSTEM REQUIREMENTS SPECIFICATION (SRS)

## 3.1 Hardware Requirements

### 3.1.1 Development & Server Environment
* **Processor**: Intel Core i5 / AMD Ryzen 5 or higher (Dual-Core 2.0 GHz minimum).
* **RAM**: 8 GB minimum (16 GB recommended for running concurrent database and development servers).
* **Storage**: At least 10 GB free space for project source code, database tables, and multimedia assets.
* **Network**: Standard Broadband / LAN connection (10 Mbps+ upload for hosting multimedia).

### 3.1.2 Client / End-User Environment
* **Device**: Desktop, Laptop, Tablet, or Smartphone.
* **RAM**: 2 GB minimum.
* **Display**: Minimum screen resolution of 1024 x 768 (fully responsive on mobile viewports down to 360 x 640).
* **Network**: Active internet connection (minimum 2 Mbps for smooth HD video streaming).

## 3.2 Software Environment
* **Operating System**: Windows 10/11, Ubuntu Linux 22.04 LTS, or macOS Sonoma.
* **Programming Language**: Python 3.10 to 3.14.
* **Web Framework**: Django 5.1.
* **Database Systems**: 
  * Development: SQLite 3.
  * Production: MySQL 8.0 with `PyMySQL` driver.
* **Frontend Framework**: Bootstrap 5.3.3, Bootstrap Icons 1.11.3.
* **Third-Party Services**: Firebase Admin SDK & Firebase Web Client SDK (for Google Authentication).
* **Web Browser**: Google Chrome, Mozilla Firefox, Microsoft Edge, or Apple Safari (HTML5 compliant).

## 3.3 Functional Requirements
The system provides the following functional capabilities:
* **Student Operations**:
  * Browse, search, and filter course catalog by category and skill level.
  * Single-click self-enrollment into published courses.
  * Video playback with responsive seeking and automatic progress recording.
  * Attempt 30-question subject quizzes with instant automated scoring.
  * View, verify, and print official EduLearn Certificates of Completion.
  * Real-time student dashboard tracking active enrollments and earned certificates.
* **Instructor Operations**:
  * Author and manage courses with rich text descriptions, levels, and thumbnails.
  * Build hierarchical curricula divided into Modules and Lessons.
  * Upload lecture video assets and downloadable supplementary resources.
  * Create assessment quizzes with randomized options and designated explanations.
  * Monitor enrollment statistics and student engagement metrics.
* **Administrative Operations**:
  * Moderate and approve courses for publication.
  * Manage user roles and system privileges via Django Admin panel.
  * Audit verification records and system-wide analytics.

## 3.4 Non-Functional Requirements
1. **Security**:
   * All user passwords hashed using **PBKDF2 with SHA-256**.
   * Anti-CSRF tokens enforced on all HTTP POST/PUT/DELETE requests.
   * SQL injection prevention via Django ORM parameterized queries.
   * XSS protection via automatic template variable escaping.
2. **Performance**:
   * Server response time under 300 ms for typical database queries.
   * Instant partial video seek within 500 ms using HTTP range requests.
3. **Availability & Reliability**:
   * 99.5% operational uptime target.
   * Resilient database transactions ensuring quiz attempts and certificate generation are atomic.
4. **Maintainability & Portability**:
   * Modular Django application structure (`apps/accounts`, `apps/courses`, `apps/quizzes`, `apps/progress`, `apps/assignments`, `apps/resources`).
   * Clean separation between business logic, database models, and presentation templates.

---

<div style="page-break-after: always;"></div>

# CHAPTER 4: SYSTEM DESIGN & ARCHITECTURE

## 4.1 Architectural Pattern (MVT)
EduLearn is developed using Django’s **Model-View-Template (MVT)** architectural design pattern, an elegant adaptation of the classic Model-View-Controller (MVC) paradigm:
* **Model**: Python classes in `models.py` mapping directly to relational database tables through Django ORM.
* **View**: Python functions or class-based views in `views.py` encapsulating the business logic, processing HTTP requests, and querying ORM models.
* **Template**: HTML5 files styled with Bootstrap 5 and customized CSS containing dynamic Django Template Language (DTL) tags to render presentation data.

## 4.2 Database Design & Relational Schema
The core entities within the EduLearn system and their relationships are structured as follows:

### Relational Schema Specifications

#### 1. Table: `accounts_user`
* `id` (PK, BigInt, Auto-Increment)
* `username` (VARCHAR(150), Unique)
* `email` (VARCHAR(254), Unique)
* `password` (VARCHAR(128), Hashed)
* `role` (VARCHAR(20), Enum: `student`, `instructor`, `admin`)
* `avatar_url` (VARCHAR(500), Nullable)
* `date_joined` (DATETIME)

#### 2. Table: `courses`
* `id` (PK, BigInt, Auto-Increment)
* `title` (VARCHAR(200))
* `slug` (VARCHAR(220), Unique Index)
* `instructor_id` (FK -> `accounts_user.id`)
* `category_id` (FK -> `categories.id`, Nullable)
* `description` (TEXT)
* `thumbnail` (VARCHAR(100), Image Path)
* `level` (VARCHAR(20), Enum: `beginner`, `intermediate`, `advanced`, `all`)
* `status` (VARCHAR(20), Enum: `draft`, `published`, `archived`)
* `created_at` (DATETIME)

#### 3. Table: `lessons`
* `id` (PK, BigInt, Auto-Increment)
* `module_id` (FK -> `modules.id`)
* `title` (VARCHAR(200))
* `lesson_type` (VARCHAR(10), Enum: `video`, `text`, `mixed`)
* `video_file` (VARCHAR(100), Video Asset File Path)
* `content` (LONGTEXT)
* `order` (SmallInt)
* `is_free_preview` (BOOLEAN)

#### 4. Table: `quizzes`
* `id` (PK, BigInt, Auto-Increment)
* `course_id` (FK -> `courses.id`)
* `title` (VARCHAR(200))
* `pass_percentage` (SmallInt, Default: 50)
* `time_limit_minutes` (SmallInt, Default: 0)
* `is_active` (BOOLEAN, Default: True)

#### 5. Table: `questions` & `options`
* `questions`: `id` (PK), `quiz_id` (FK), `text` (TEXT), `marks` (SmallInt), `explanation` (TEXT), `order` (SmallInt).
* `options`: `id` (PK), `question_id` (FK), `text` (VARCHAR(500)), `is_correct` (BOOLEAN).

#### 6. Table: `certificates`
* `id` (PK, BigInt, Auto-Increment)
* `certificate_id` (VARCHAR(32), Unique, e.g., `EDU-A1B2C3D4`)
* `student_id` (FK -> `accounts_user.id`)
* `course_id` (FK -> `courses.id`)
* `quiz_attempt_id` (FK -> `quiz_attempts.id`, Nullable)
* `score_percentage` (FLOAT)
* `issued_at` (DATETIME)

---

<div style="page-break-after: always;"></div>

# CHAPTER 5: MODULE IMPLEMENTATION & ALGORITHMS

## 5.1 Dual-Channel Authentication Module
To eliminate user friction, EduLearn was engineered with two distinct authentication channels:
1. **Custom Model Backend (`EmailOrUsernameModelBackend`)**:
   Django’s stock authentication only authenticates by `username`. Our custom backend checks if the input matches an `email` or `username` attribute, allowing users to log in with whichever identifier they prefer.
2. **Google Firebase OAuth 2.0 Integration**:
   A client-side Firebase popup triggers authenticated credential handshakes with Google. The client submits the returned JSON Web Token (JWT) to the server endpoint `/accounts/firebase-auth/`. The server verifies the token against Google's public keys via `firebase_admin.auth.verify_id_token()`, extracts user metadata, and transparently registers or logs in the Django user session.

## 5.2 HTTP Byte-Range Video Streaming Middleware
Standard static file handlers in Django or basic web servers read entire files into memory and send an `HTTP 200 OK` header with the full content length. This breaks video seeking on iOS, Chrome, and Safari, which require `HTTP 206 Partial Content` with `Accept-Ranges: bytes`.

To solve this without needing an expensive third-party video host, we authored custom middleware (`elearning/middleware.py`). When a browser requests a specific byte offset (e.g., `Range: bytes=1048576-`), the middleware parses the start and end offsets, seeks directly into the file stream using `file.seek(start)`, and emits chunks up to the requested buffer limit with status code `206`.

## 5.3 Automated Assessment Engine (90 Questions Seeded)
To establish rigorous evaluation standards across the platform, a dedicated database seeder was implemented (`fixtures/seed_30_questions.py`) that populated **at least 30 high-quality questions for each of the three active courses**:

1. **Complete Python Programming Bootcamp** (30 Questions):
   * Topics: Primitive types, mutability, slicing, list comprehensions, `*args`/`**kwargs`, decorators, OOP inheritance, dunder methods, exception hierarchies, context managers (`with`), and generators.
2. **Django Web Development: Build Real Projects** (30 Questions):
   * Topics: MVT architecture, `settings.py`, URL dispatchers, ORM queries, foreign key cascade behaviors, database migrations, template inheritance, CSRF protection, middleware pipelines, and signals.
3. **Data Science with Python: From Zero to Hero** (30 Questions):
   * Topics: NumPy array broadcasting, vectorization, Pandas Series/DataFrames, `loc` vs `iloc`, missing data handling (`fillna`), aggregation (`groupby`), Seaborn/Matplotlib plotting, train/test splitting, precision/recall, and F1 metrics.

### Evaluation & Threshold Algorithm
Each question is worth 1 mark. Upon form submission:
* Percentage Score = (Total Marks Awarded / Total Quiz Marks) * 100
* The passing criterion was updated across models and existing records to **50%**:
  `Passed = (Percentage Score >= 50)`

## 5.4 EduLearn Verifiable Digital Certificate Engine
When a student achieves `Score >= 50%`, the system automatically issues a verifiable certificate record:
* **Unique ID Generation**: A pseudo-unique verification code is minted in the format `EDU-` followed by an 8-character uppercase hexadecimal string:
  `Certificate ID = "EDU-" + UUID4()[0:8].upper()`
* **Persistent Verification**: Stored in the `Certificate` model linking student, course, attempt reference, percentage, and issue date.
* **Responsive & Print-Ready View**: The `/certificates/<certificate_id>/` view renders an official parchment layout featuring EduLearn gold and navy branding, verified ribbon seal, student name, instructor name, and verification token. Integrated CSS `@media print` rules strip navigation headers, ensuring pristine A4/Letter landscape printing or PDF generation.

---

<div style="page-break-after: always;"></div>

# CHAPTER 6: TESTING & QUALITY ASSURANCE

## 6.1 Testing Methodology
The EduLearn platform underwent rigorous multi-phase testing:
* **Unit Testing**: Validating model constraints, custom methods (`get_course_completion`), and slug auto-generation.
* **Integration Testing**: Verifying that quiz submissions trigger score computations, update enrollment status, and instantiate certificate records atomically.
* **Functional & System Testing**: Simulating end-to-end user journeys (Registration -> Enrollment -> Video Playback -> Quiz Examination -> Certificate Download).
* **Cross-Browser & Responsive Testing**: Validating layouts on Chrome, Edge, Firefox, and mobile Safari viewports.

## 6.2 Test Cases and Results Matrix

| Test ID | Test Scenario | Input Data | Expected Result | Actual Result | Status |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Dual Authentication with Username | `username: student1`, `password: ******` | Successful login, session established, redirect to dashboard | User authenticated, redirected to dashboard | **PASS** |
| **TC-02** | Dual Authentication with Email | `email: student1@example.com`, `password: ******` | Successful login via custom backend | User authenticated, redirected to dashboard | **PASS** |
| **TC-03** | Course Catalog Filtering | Category filter: "Programming" | Only courses under "Programming" category displayed | Filtered catalog rendered correctly | **PASS** |
| **TC-04** | Course Self-Enrollment | Click "Enroll Now" on course page | Enrollment created in DB; access granted to all lessons | Enrolled status displayed; lesson player active | **PASS** |
| **TC-05** | Video Seeking via Range Header | HTTP Header: `Range: bytes=1048576-` | Response status `206 Partial Content` with requested byte stream | Status `206` received; video seeks instantly | **PASS** |
| **TC-06** | Quiz Question Bank Verification | Query course quizzes | Each of the 3 courses has exactly 30 questions | 30 questions confirmed per course (90 total) | **PASS** |
| **TC-07** | Quiz Evaluation (Passing) | 20 correct answers out of 30 (66.7%) | Score >= 50%; Quiz marked PASSED; Certificate created | Result shows Passed; Certificate button displayed | **PASS** |
| **TC-08** | Quiz Evaluation (Failing) | 12 correct answers out of 30 (40.0%) | Score < 50%; Quiz marked FAILED; No certificate issued | Result shows Failed; Retake button displayed | **PASS** |
| **TC-09** | Certificate Verification Access | GET `/certificates/EDU-XXXXXXXX/` | Certificate rendered with student name, course, instructor, and date | Certificate verified and rendered perfectly | **PASS** |
| **TC-10** | Student Dashboard Certificates List | Student views Dashboard | "My Certificates" section lists all earned credentials with links | Certificates displayed with view/print links | **PASS** |

---

<div style="page-break-after: always;"></div>

# CHAPTER 7: RESULTS AND DISCUSSION

## 7.1 User Interface Walkthrough
* **Landing Page (`/`)**: Displays hero banner, platform statistics (total published courses, registered students, instructors), featured course cards with instructor credentials, and responsive navigation bar.
* **Course Catalog (`/courses/`)**: Includes real-time search by keywords, category pills, difficulty level badges (Beginner, Intermediate, Advanced), and pricing/free indicators.
* **Course Learning Interface (`/courses/<slug>/learn/`)**: Features a modern dark-themed distraction-free player. The left drawer houses the collapsible curriculum index with visual indicators for completed lessons. The main viewport hosts the HTML5 video player and lesson notes.
* **Quiz Arena (`/quizzes/<id>/attempt/`)**: Clean, distraction-free assessment layout displaying question prompts, radio button option selectors, marks indication, and final submission modal.
* **Certificate Presentation (`/certificates/<id>/`)**: Formal decorative credential featuring dual navy-gold frame styling, verified badge stamp, dynamic student and course names, and a one-click "Print / Save as PDF" action.

## 7.2 Discussion of Engineering Outcomes
The deployment and validation of EduLearn confirmed that a modern, full-featured LMS can be operated with minimal infrastructure overhead. Implementing the byte-range streaming middleware eliminated video playback freezing entirely. The seeding of 30 questions per subject established a legitimate academic assessment standard, and lowering the passing mark to 50% aligned the platform with conventional university grading benchmarks.

---

<div style="page-break-after: always;"></div>

# CHAPTER 8: CONCLUSION & FUTURE WORK

## 8.1 Summary of Completed Work
The EduLearn project successfully met all specified design and implementation goals:
1. Developed a robust, responsive web-based Learning Management System using **Django 5** and **Bootstrap 5**.
2. Designed a dual-channel authentication backend allowing both Email/Username credential sign-in and Google OAuth 2.0 single-sign-on.
3. Created an HTTP Byte-Range Video Streaming engine supporting smooth seekable video playback without requiring external CDN servers.
4. Curated, validated, and seeded **90 comprehensive MCQ questions** across Python, Django, and Data Science (30 questions each).
5. Configured the evaluation engine with a standardized **50% passing threshold**.
6. Implemented an automated **Digital Certificate Generation & Verification Engine** complete with cryptographic ID verification and print-to-PDF formatting.
7. Enhanced Student and Instructor Dashboards with real-time course progress tracking and certificate showcases.

## 8.2 Limitations
* **Asynchronous Live Streaming**: Current lectures are pre-recorded video assets; live interactive video conferencing (e.g., WebRTC / Zoom integration) is not yet supported.
* **Automated Coding Sandbox**: Programming quizzes are currently multiple-choice questions; in-browser Python code execution is an opportunity for future enhancement.

## 8.3 Future Enhancements
* **In-Browser Code Playground**: Integrating a WebAssembly (Pyodide) or Dockerized sandboxed code runner for direct coding assignments.
* **AI-Powered Recommendation Engine**: Utilizing collaborative filtering to suggest personalized courses based on a student’s previous quiz performance.
* **Mobile Application**: Developing companion Android and iOS applications using Flutter or React Native backed by the existing Django REST Framework API endpoints.
* **Payment Gateway**: Integrating Razorpay / Stripe for paid course transactions and instructor payouts.

---

<div style="page-break-after: always;"></div>

# REFERENCES

1. **Django Software Foundation**. (2024). *Django Documentation (Version 5.1)*. Retrieved from https://docs.djangoproject.com/
2. **Van Rossum, G., & Drake, F. L.** (2009). *Python 3 Reference Manual*. Scotts Valley, CA: CreateSpace.
3. **Fielding, R., et al.** (1999). *Hypertext Transfer Protocol -- HTTP/1.1 (RFC 2616)*. Section 14.35: Range Retrieval Requests. Internet Engineering Task Force (IETF).
4. **Bootstrap Team**. (2024). *Bootstrap 5 Documentation*. Retrieved from https://getbootstrap.com/
5. **Google Firebase**. (2024). *Firebase Authentication Documentation*. Retrieved from https://firebase.google.com/docs/auth
6. **Pressman, R. S.** (2014). *Software Engineering: A Practitioner's Approach* (8th ed.). McGraw-Hill Education.
7. **Elmasri, R., & Navathe, S. B.** (2015). *Fundamentals of Database Systems* (7th ed.). Pearson.

---

<div style="page-break-after: always;"></div>

# APPENDIX: CORE CODE LISTINGS

### Appendix A: Custom Authentication Backend (`apps/accounts/backends.py`)
```python
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from django.db.models import Q

UserModel = get_user_model()

class EmailOrUsernameModelBackend(ModelBackend):
    """Allows users to sign in with either their email address or their username."""
    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            username = kwargs.get(UserModel.USERNAME_FIELD)
        if not username or not password:
            return None
        try:
            user = UserModel.objects.get(Q(username__iexact=username) | Q(email__iexact=username))
        except UserModel.DoesNotExist:
            UserModel().set_password(password)
            return None
        except UserModel.MultipleObjectsReturned:
            user = UserModel.objects.filter(Q(username__iexact=username) | Q(email__iexact=username)).first()

        if user and user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
```

### Appendix B: Certificate Model (`apps/courses/models.py`)
```python
import uuid
from django.db import models
from django.conf import settings

def generate_certificate_id():
    return f"EDU-{uuid.uuid4().hex[:8].upper()}"

class Certificate(models.Model):
    certificate_id = models.CharField(max_length=32, unique=True, default=generate_certificate_id)
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='certificates')
    course = models.ForeignKey('Course', on_delete=models.CASCADE, related_name='certificates')
    quiz_attempt = models.ForeignKey('quizzes.QuizAttempt', on_delete=models.SET_NULL, null=True, blank=True, related_name='certificates')
    score_percentage = models.FloatField(default=100.0)
    issued_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'certificates'
        unique_together = [['student', 'course']]
        ordering = ['-issued_at']

    def __str__(self):
        return f"Certificate {self.certificate_id}: {self.student.username} - {self.course.title}"
```

---
*End of Project Report.*


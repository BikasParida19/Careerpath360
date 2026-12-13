# 🎓 CareerPath360 — All-in-One Student Career Platform

> A production-ready, enterprise-grade web application engineered to guide students from their **First Year of College to Dream Placement**, covering skill building, portfolio validation, internships, entrepreneurship, and 360° progress tracking powered by live job-market intelligence.

---

## 🏗️ Architecture & Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | React 18, TypeScript, Vite, Tailwind CSS, React Router v6, TanStack Query, Zustand, Recharts, Lucide Icons |
| **Backend API** | Node.js, NestJS (TypeScript), REST API, Swagger/OpenAPI, Passport JWT, Bcrypt |
| **Database & Cache** | PostgreSQL with pgvector, Prisma ORM, Redis 7 (BullMQ & Cache) |
| **Search Engine** | Meilisearch |
| **Analytics & AI** | Python FastAPI (pandas, scikit-learn, cosine similarity, time-series forecasting) |
| **DevOps & Containers**| Docker, Docker Compose, GitHub Actions CI/CD |

---

## 👥 User Roles (RBAC)

1. **Student**: Learns courses, tracks placement readiness, passes onboarding quizzes, builds verified portfolios, applies to internships & jobs.
2. **Employer / Recruiter**: Posts vacancies, filters candidates with ATS scores, schedules interviews, and drives campus hiring.
3. **Mentor / Faculty**: Authors course curricula, reviews student code submissions, and guides batch progress.
4. **College Admin / Placement Officer**: Monitors college-wide readiness metrics, department CTC averages, and campus placement drives.
5. **Super Admin**: Manages system security, audit logs, and infrastructure configurations.

---

## 📊 Database Schema (Prisma) & ER Diagram

```mermaid
erDiagram
    User ||--o| StudentProfile : "has"
    User ||--o| EmployerProfile : "has"
    User ||--o{ RefreshToken : "owns"
    User ||--o{ Enrollment : "enrolls in"
    User ||--o{ Application : "submits"
    User ||--o{ Resume : "creates"
    User ||--o{ StartupIdea : "founds"

    College ||--o{ Department : "contains"
    College ||--o{ PlacementDrive : "hosts"
    StudentProfile }o--|| College : "attends"
    StudentProfile }o--|| Department : "belongs to"
    StudentProfile ||--o{ UserSkill : "possesses"
    StudentProfile ||--o{ Project : "showcases"

    Skill ||--o{ UserSkill : "referenced in"
    Skill ||--o{ JobSkill : "required in"

    Course ||--o{ CourseModule : "contains"
    CourseModule ||--o{ Lesson : "contains"
    Lesson ||--o| Quiz : "assesses"
    Course ||--o{ Enrollment : "has"

    EmployerProfile ||--o{ Job : "posts"
    Job ||--o{ JobSkill : "requires"
    Job ||--o{ Application : "receives"
    Application ||--o{ Interview : "progresses to"
```

---

## ⚡ Quick Start

### 1. Prerequisites
- **Node.js**: v18+ (tested on Node v20/24)
- **Docker & Docker Compose** (for PostgreSQL, Redis, Meilisearch)
- **Python**: 3.10+ (for FastAPI analytics service)

### 2. Running with Docker Compose (Recommended)
```bash
# Start all platform microservices (Postgres, Redis, Meilisearch, Backend, Frontend, Analytics)
docker-compose up -d
```

### 3. Running Locally (Individual Services)

#### A. Frontend (React 18 + Vite)
```bash
cd frontend
npm install
npm run dev
# Running on http://localhost:3000
```

#### B. Backend (NestJS + Prisma)
```bash
cd backend
npm install
npx prisma generate
npm run start:dev
# Running on http://localhost:4000
# Swagger API docs active at http://localhost:4000/api/docs
```

#### C. Analytics Microservice (FastAPI)
```bash
cd analytics-service
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
# Running on http://localhost:8000
# Interactive OpenAPI docs at http://localhost:8000/docs
```

---

## 🔑 Pre-Configured Test Accounts

| Role | Email | Password |
|---|---|---|
| **Student** | `student@careerpath360.edu` | `Password@123` |
| **Employer** | `recruiter@techcorp.io` | `Password@123` |
| **Mentor** | `mentor@careerpath360.edu` | `Password@123` |
| **College Admin** | `placement@apex.edu` | `Password@123` |
| **Super Admin** | `admin@careerpath360.edu` | `Password@123` |

*Note: The frontend includes a **One-Click Instant Persona Switcher** on the login page and navigation bar so you can test all 5 roles without typing.*

---

## 🚀 Build Order & Roadmap

- ✅ **Phase 1: Project Setup, Auth, Roles, Profiles & Onboarding** *(Completed)*
- ⏳ **Phase 2: Learning Platform (LMS) & Progress Tracking**
- ⏳ **Phase 3: Job Portal, ATS Resumes & Applications**
- ⏳ **Phase 4: Tracking & Reports (Skill-Gap Analysis & PDF)**
- ⏳ **Phase 5: Job-Market Intelligence & AI Recommendations**
- ⏳ **Phase 6: Entrepreneurship Hub & Community**
- ⏳ **Phase 7: Admin, Testing, Security Hardening & Deployment**

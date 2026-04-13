## 1. 프로젝트 개요

회의 내용을 바탕으로 프로젝트의 태스크를 정리하고 관리할 수 있는 웹 서비스입니다. 학교 구글 계정 기반 로그인으로 사용자 접근을 제한하며, 프로젝트·태스크·회의록을 관리할 수 있도록 설계합니다. 추후에는 AI를 활용해 회의록을 분석하고 태스크를 자동 추천하는 기능까지 확장하는 것을 목표로 합니다.

## 2. 프로젝트 목표

- 학교 계정 기반의 안전한 로그인 환경 제공
- 프로젝트별 태스크와 회의록을 한곳에서 관리
- 회의 내용을 바탕으로 업무를 체계적으로 정리
- 추후 AI를 활용한 태스크 추천 기능 확장

## 3. 핵심 기능

### 3.1 인증

- Google OAuth 2.0 로그인
- `@g.yju.ac.kr` 계정만 로그인 허용
- 로그인 후 JWT 발급 및 사용자 인증 유지

### 3.2 프로젝트 관리

- 프로젝트 생성
- 프로젝트 목록 조회
- 프로젝트 상세 조회
- 프로젝트 설명 및 마감일 관리

### 3.3 태스크 관리

- 태스크 생성
- 태스크 목록 조회
- 태스크 수정
- 태스크 삭제
- 상태 및 우선순위 관리

### 3.4 회의록 관리

- 회의록 작성
- 회의록 목록 조회
- 프로젝트별 회의 내용 저장

### 3.5 AI 기능 (추후 확장)

- 회의록 내용 분석
- 태스크 자동 추천
- 추천 우선순위 제안

## 4. 기술 스택

### 프론트엔드

- Vue 3
- Vite
- Vue Router
- Pinia
- Axios

### 백엔드

- FastAPI
- SQLAlchemy
- Alembic
- Pydantic

### 데이터베이스

- PostgreSQL

### 인증

- Google OAuth 2.0
- JWT

### 개발 환경

- VSCode
- Git / GitHub
- Docker (추후 도입 가능)

## 5. 기술 선택 이유

### Vue 3

컴포넌트 기반으로 화면을 나누기 좋고 SPA 구조를 빠르게 구현할 수 있어 프론트엔드 개발에 적합합니다.

### FastAPI

Python 기반이라 AI 기능 확장에 유리하며, 자동 API 문서 기능을 통해 백엔드 개발과 테스트를 효율적으로 진행할 수 있습니다.

### PostgreSQL

관계형 데이터 처리에 강하고 텍스트 기반 데이터와 확장성 측면에서 유리하여 프로젝트 성격에 잘 맞습니다.

### SQLAlchemy + Alembic

ORM을 통해 DB 모델을 코드로 관리하고, 마이그레이션을 통해 스키마 변경 이력을 안정적으로 관리할 수 있습니다.

### Google OAuth 2.0

학교 계정만 허용하는 인증 구조를 효율적으로 구현할 수 있으며, 직접 비밀번호를 관리하지 않아도 되는 장점이 있습니다.

## 6. DB 스키마

```sql
Table users {
  id int [pk, increment]
  google_id varchar [not null, unique]
  email varchar [not null, unique]
  name varchar [not null]
  created_at timestamp
}

Table projects {
  id int [pk, increment]
  user_id int [not null, ref: > users.id]
  title varchar [not null]
  description text
  created_at timestamp
  deadline_at timestamp
}

Table tasks {
  id int [pk, increment]
  project_id int [not null, ref: > projects.id]
  title varchar [not null]
  description text
  status varchar [not null, default: 'todo']
  priority varchar [not null, default: 'medium']
  deadline_at timestamp
  created_at timestamp
  updated_at timestamp
}

Table meetings {
  id int [pk, increment]
  project_id int [not null, ref: > projects.id]
  content text [not null]
  created_at timestamp
}
```

## 7. 프로젝트 폴더 구조

```
project-root/
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── views/
│   │   ├── router/
│   │   ├── stores/
│   │   ├── services/
│   │   ├── utils/
│   │   ├── App.vue
│   │   └── main.js
│   ├── public/
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── endpoints/
│   │   │   │   ├── auth.py
│   │   │   │   ├── projects.py
│   │   │   │   ├── tasks.py
│   │   │   │   └── meetings.py
│   │   │   └── api_router.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   ├── session.py
│   │   │   └── init_db.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── project.py
│   │   │   ├── task.py
│   │   │   └── meeting.py
│   │   ├── schemas/
│   │   │   ├── user.py
│   │   │   ├── project.py
│   │   │   ├── task.py
│   │   │   └── meeting.py
│   │   ├── services/
│   │   │   └── auth_service.py
│   │   └── main.py
│   ├── alembic/
│   ├── requirements.txt
│   └── .env
│
└── README.md
```

## 8. API 명세 초안

### 8.1 Auth

### POST `/auth/google`

구글 로그인 토큰을 받아 학교 계정 여부를 확인하고 로그인 처리 후 JWT를 발급합니다.

### GET `/auth/me`

현재 로그인한 사용자 정보를 조회합니다.

### 8.2 Projects

### POST `/projects`

새 프로젝트를 생성합니다.

### GET `/projects`

현재 사용자의 프로젝트 목록을 조회합니다.

### GET `/projects/{project_id}`

특정 프로젝트의 상세 정보를 조회합니다.

### 8.3 Tasks

### POST `/tasks`

특정 프로젝트에 태스크를 생성합니다.

### GET `/tasks?project_id={project_id}`

특정 프로젝트의 태스크 목록을 조회합니다.

### PATCH `/tasks/{task_id}`

태스크를 수정합니다.

### DELETE `/tasks/{task_id}`

태스크를 삭제합니다.

### 8.4 Meetings

### POST `/meetings`

특정 프로젝트에 회의록을 저장합니다.

### GET `/meetings?project_id={project_id}`

특정 프로젝트의 회의록 목록을 조회합니다.

### 8.5 AI (추후 확장)

### POST `/ai/tasks/suggest`

회의록을 기반으로 태스크를 추천합니다.

## 9. 개발 우선순위

1. 기술 스택 확정
2. 프로젝트 폴더 구조 생성
3. PostgreSQL DB 연결
4. SQLAlchemy 모델 작성
5. Alembic 초기 마이그레이션 설정
6. Google OAuth 로그인 구현
7. 프로젝트 CRUD 구현
8. 회의록 CRUD 구현
9. 태스크 CRUD 구현
10. AI 태스크 추천 기능 확장

## 10. 기대 효과

- 프로젝트 관리와 회의 내용 정리를 한 번에 처리 가능
- 회의 후 해야 할 일을 더 명확하게 정리 가능
- 학교 내부 사용자 전용 서비스로 활용 가능
- 추후 AI 기능 확장 시 실질적인 업무 보조 서비스로 발전 가능

## 11. 향후 확장 방향

- AI 기반 회의록 요약
- AI 태스크 추천 승인 기능
- 프로젝트 멤버 초대 기능
- 태스크 필터 및 검색 기능
- 일정 관리 및 캘린더 연동
- 알림 기능 추가

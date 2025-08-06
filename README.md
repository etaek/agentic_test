# FastAPI Authentication Server

이메일과 비밀번호를 이용한 간단한 회원가입 및 로그인 기능을 제공하는 FastAPI 기반 API 서버입니다.

## 주요 기능

- 🔐 이메일/비밀번호 기반 회원가입
- 🔑 JWT 토큰 기반 로그인
- 🛡️ 보호된 엔드포인트 접근
- 📁 JSON 파일 기반 사용자 데이터 저장

## API 엔드포인트

### 1. 회원가입
- **POST** `/register`
- 이메일과 비밀번호로 새 계정 생성
- 비밀번호는 bcrypt로 해시 처리

### 2. 로그인
- **POST** `/login`
- 이메일과 비밀번호로 인증
- 성공 시 JWT 토큰 반환

### 3. 사용자 정보 조회
- **GET** `/me`
- JWT 토큰 필요 (Authorization: Bearer <token>)
- 현재 로그인한 사용자 정보 반환

## 설치 및 실행

### 1. 의존성 설치
```bash
pip install -r requirements.txt
```

### 2. 서버 실행
```bash
# 방법 1: Python으로 직접 실행
python main.py

# 방법 2: Uvicorn으로 실행
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. API 문서 확인
서버 실행 후 다음 URL에서 자동 생성된 API 문서를 확인할 수 있습니다:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 사용 예시

### 회원가입
```bash
curl -X POST "http://localhost:8000/register" \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password123"}'
```

### 로그인
```bash
curl -X POST "http://localhost:8000/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password123"}'
```

### 사용자 정보 조회
```bash
curl -X GET "http://localhost:8000/me" \
  -H "Authorization: Bearer <your-jwt-token>"
```

## 프로젝트 구조

```
fastapi-auth-server/
├── main.py                 # 메인 FastAPI 애플리케이션
├── requirements.txt        # Python 의존성
├── users.json             # 사용자 데이터 (자동 생성)
├── tests/                 # 테스트 파일
├── docs/                  # 문서
└── README.md              # 프로젝트 설명
```

## 보안 고려사항

⚠️ **개발용 설정**: 이 프로젝트는 개발 및 학습 목적으로 설계되었습니다.

프로덕션 환경에서는 다음 사항을 고려해야 합니다:
- SECRET_KEY를 환경 변수로 관리
- 실제 데이터베이스 사용 (PostgreSQL, MySQL 등)
- HTTPS 사용
- 토큰 만료 시간 조정
- 비밀번호 복잡성 검증
- Rate limiting 구현

## 기술 스택

- **FastAPI**: 현대적이고 빠른 Python 웹 프레임워크
- **Uvicorn**: ASGI 서버
- **bcrypt**: 비밀번호 해싱
- **PyJWT**: JWT 토큰 처리
- **Pydantic**: 데이터 검증 및 직렬화

# API Documentation

## Authentication Flow

1. **Register** a new user with email and password
2. **Login** to receive a JWT token
3. Use the token to access **protected endpoints**

## Endpoints

### POST /register

Register a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "your_password"
}
```

**Response (200):**
```json
{
  "email": "user@example.com"
}
```

**Error (400):**
```json
{
  "detail": "Email already registered"
}
```

### POST /login

Authenticate user and receive JWT token.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "your_password"
}
```

**Response (200):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error (401):**
```json
{
  "detail": "Incorrect email or password"
}
```

### GET /me

Get current user information (requires authentication).

**Headers:**
```
Authorization: Bearer <your_jwt_token>
```

**Response (200):**
```json
{
  "email": "user@example.com"
}
```

**Error (401):**
```json
{
  "detail": "Could not validate credentials"
}
```

## Security

- Passwords are hashed using bcrypt
- JWT tokens expire after 30 minutes
- Protected endpoints require valid Bearer token

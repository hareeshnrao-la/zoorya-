# Zoorya Secure Local Project

## Security layer added

The supplied FastAPI backend already had JWT creation and a `get_current_user()` validator. The application endpoints now explicitly depend on that validator, so an unauthenticated request receives `401 Unauthorized`. fileciteturn4file0L1-L20

### Public
- `/user/signup`
- `/user/token`
- `/user/refresh`
- `/user/logout`

### Protected
- `/save_student_form/`
- `/select_mood/`
- `/submit_lesson/`
- `/get_lessons/`
- `/add_doubt/`
- `/get_doubts/`
- `/export_doubts/`
- `/assign_homework/`
- `/get_homework/{student_name}`
- `/generate/`

### Ownership
The authenticated username is checked for profile, doubt, homework, and generation requests so one user cannot simply submit another student's name.

### Frontend
All protected application calls use `customFetch()` from `js/auth-core.js`. It sends the Bearer access token and refreshes it when a protected request returns 401.

Backend URL is fixed to:

`http://127.0.0.1:8000`

Run:
1. `run_backend.bat`
2. `run_frontend.bat`
3. Open `http://127.0.0.1:5500/register.html`

For production, also use a strong secret, HTTPS, restricted CORS, rate limiting, and refresh-token rotation.

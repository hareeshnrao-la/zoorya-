import { checkSilentLogin, executeLogin, customFetch, clearAuthData } from './auth-core.js';

let isRedirecting = false;

function redirectToHome() {
  if (isRedirecting) return;
  isRedirecting = true;
  window.location.replace('home.html');
}

function showView(name) {
  document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
  const target = document.getElementById('view-' + name);
  if (target) target.classList.add('active');
}

window.showView = showView;

document.addEventListener('DOMContentLoaded', async () => {
  const refreshToken = localStorage.getItem('zr_refresh');
  if (refreshToken) {
    const valid = await checkSilentLogin();
    if (valid) { redirectToHome(); return; }
  }

  showView('terms');

  const authForm = document.getElementById('authForm');
  if (!authForm) return;

  authForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const username = document.getElementById('username')?.value.trim() || '';
    const email    = document.getElementById('email')?.value.trim() || '';
    const interest = document.getElementById('reg_interest')?.value.trim() || '';
    const status   = document.getElementById('authStatus');
    const button   = document.getElementById('submit-btn');

    if (!username || !email) {
      status.style.color = '#e53935';
      status.textContent = 'Please fill in username and email.';
      return;
    }

    button.disabled = true;
    status.style.color = '#888';
    status.textContent = 'Creating your account...';

    try {
      // Try signup (400 = already exists, that's fine)
      const signupRes = await fetch('http://127.0.0.1:8000/user/signup', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, email, password: email })
      });

      if (!signupRes.ok && signupRes.status !== 400) {
        const err = await signupRes.json().catch(() => ({}));
        throw new Error(err.detail || 'Registration failed.');
      }

      status.textContent = 'Signing you in...';

      const loggedIn = await executeLogin(username, email, false);
      if (!loggedIn) throw new Error('Login credentials were rejected.');

      localStorage.setItem('zr_user', username);

      if (interest) {
        await customFetch('/save_student_form/', {
          method: 'POST',
          body: new URLSearchParams({
            name: username, email,
            class_name: '', section: '',
            interested_topic: interest,
            communication_style: ''
          })
        });
      }

      status.style.color = '#2e7d32';
      status.textContent = 'Success! Entering Zoorya...';
      redirectToHome();

    } catch (err) {
      clearAuthData();
      status.style.color = '#e53935';
      status.textContent = err.message || 'Could not connect to backend.';
      button.disabled = false;
    }
  });
});

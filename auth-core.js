const BASE_URL = "http://127.0.0.1:8000";

let accessToken = null;
let isRefreshing = false;
let refreshPromise = null;
let isRedirecting = false;

// ── Core authenticated fetch ──────────────────────────────────────────
export async function customFetch(endpoint, options = {}) {
  const requestOptions = { ...options };
  delete requestOptions._retry;

  const headers = new Headers(options.headers || {});
  if (accessToken) {
    headers.set("Authorization", `Bearer ${accessToken}`);
  }
  requestOptions.headers = headers;

  let response;
  try {
    response = await fetch(`${BASE_URL}${endpoint}`, requestOptions);
  } catch {
    throw new Error("Could not connect to Zoorya backend.");
  }

  if (response.status !== 401 || options._retry) {
    return response;
  }

  const refreshed = await refreshAccessToken();
  if (!refreshed) {
    clearAuthData();
    redirectToRegister();
    return response;
  }

  const retryHeaders = new Headers(options.headers || {});
  retryHeaders.set("Authorization", `Bearer ${accessToken}`);

  try {
    return await fetch(`${BASE_URL}${endpoint}`, {
      ...options,
      _retry: true,
      headers: retryHeaders,
    });
  } catch {
    throw new Error("Could not connect to Zoorya backend.");
  }
}

// ── Token refresh ─────────────────────────────────────────────────────
async function refreshAccessToken() {
  if (isRefreshing && refreshPromise) {
    return refreshPromise;
  }

  const refreshToken = localStorage.getItem("zr_refresh");
  if (!refreshToken) return false;

  isRefreshing = true;

  refreshPromise = (async () => {
    try {
      const response = await fetch(`${BASE_URL}/user/refresh`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ refresh_token: refreshToken }),
      });

      if (!response.ok) { clearAuthData(); return false; }

      const data = await response.json();
      if (!data.access_token) { clearAuthData(); return false; }

      accessToken = data.access_token;
      return true;
    } catch {
      clearAuthData();
      return false;
    } finally {
      isRefreshing = false;
      refreshPromise = null;
    }
  })();

  return refreshPromise;
}

// ── Silent login check ────────────────────────────────────────────────
export async function checkSilentLogin() {
  const refreshToken = localStorage.getItem("zr_refresh");
  if (!refreshToken) return false;
  return await refreshAccessToken();
}

// ── Login ─────────────────────────────────────────────────────────────
export async function executeLogin(username, password, redirect = true) {
  const formData = new FormData();
  formData.append("username", username);
  formData.append("password", password);

  try {
    const response = await fetch(`${BASE_URL}/user/token`, {
      method: "POST",
      body: formData,
    });

    const data = await response.json().catch(() => ({}));
    if (!response.ok || !data.access_token || !data.refresh_token) return false;

    accessToken = data.access_token;
    localStorage.setItem("zr_refresh", data.refresh_token);
    localStorage.setItem("zr_user", username);

    if (redirect) window.location.replace("home.html");
    return true;
  } catch {
    console.error("Login request failed.");
    return false;
  }
}

// ── Logout ────────────────────────────────────────────────────────────
export async function executeLogout(redirect = true) {
  const refreshToken = localStorage.getItem("zr_refresh");
  try {
    if (refreshToken) {
      await fetch(`${BASE_URL}/user/logout`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ refresh_token: refreshToken }),
      });
    }
  } catch {
    console.error("Logout request failed.");
  } finally {
    clearAuthData();
    if (redirect) redirectToRegister();
  }
}

// ── Auth data helpers ─────────────────────────────────────────────────
export function clearAuthData() {
  accessToken = null;
  localStorage.removeItem("zr_refresh");
  localStorage.removeItem("zr_user");
}

export function getAccessToken() { return accessToken; }
export function getBaseURL()     { return BASE_URL; }

// ── API helpers ───────────────────────────────────────────────────────
export async function selectMood(mood) {
  const res  = await customFetch("/select_mood/", { method: "POST", body: new URLSearchParams({ mood }) });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "Could not save mood.");
  return data;
}

export async function saveStudentProfile(profile) {
  const res  = await customFetch("/save_student_form/", {
    method: "POST",
    body: new URLSearchParams({
      name:                profile.name               || "",
      email:               profile.email              || "",
      class_name:          profile.class_name         || "",
      section:             profile.section            || "",
      interested_topic:    profile.interested_topic   || "",
      communication_style: profile.communication_style || "",
    }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "Could not save profile.");
  return data;
}

export async function generateAI(question, mood = "descriptive", studentName = "") {
  const res  = await customFetch("/generate/", {
    method: "POST",
    body: new URLSearchParams({ question, mood, student_name: studentName }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "AI generation failed.");
  return data;
}

export async function addDoubt(studentName, topic, doubt) {
  const res  = await customFetch("/add_doubt/", {
    method: "POST",
    body: new URLSearchParams({ student_name: studentName, topic, doubt }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "Could not submit doubt.");
  return data;
}

export async function getDoubts() {
  const res  = await customFetch("/get_doubts/");
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "Could not load doubts.");
  return data;
}

export async function getLessons() {
  const res  = await customFetch("/get_lessons/");
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "Could not load lessons.");
  return data;
}

export async function submitLesson(subject, topic, explanation) {
  const res  = await customFetch("/submit_lesson/", {
    method: "POST",
    body: new URLSearchParams({ subject, topic, explanation }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "Could not submit lesson.");
  return data;
}

export async function assignHomework(studentName, subject, topic, homeworkTask, dueDate) {
  const res  = await customFetch("/assign_homework/", {
    method: "POST",
    body: new URLSearchParams({
      student_name:  studentName,
      subject, topic,
      homework_task: homeworkTask,
      due_date:      dueDate,
    }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "Could not assign homework.");
  return data;
}

export async function getHomework(studentName) {
  const res  = await customFetch(`/get_homework/${encodeURIComponent(studentName)}`);
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || data.error || "Could not load homework.");
  return data;
}

export async function requireAuthentication() {
  const loggedIn = await checkSilentLogin();
  if (!loggedIn) { redirectToRegister(); return false; }
  return true;
}

// ── Internal redirect ─────────────────────────────────────────────────
function redirectToRegister() {
  if (window.location.pathname.includes("register.html") || isRedirecting) return;
  isRedirecting = true;
  window.location.replace("register.html");
}

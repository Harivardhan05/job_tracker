async function login() {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;
  const errorEl = document.getElementById("error");

  try {
    const data = await apiFetch("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    });

    localStorage.setItem("token", data.access_token);
    window.location.href = "/dashboard";
  } catch (err) {
    errorEl.innerText = err.detail || "Login failed";
  }
}

function logout() {
  localStorage.removeItem("token");
  window.location.href = "/";
}

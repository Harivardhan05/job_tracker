async function loadDashboard() {
  try {
    const data = await apiFetch("/dashboard");

    document.getElementById("stats").innerHTML = `
      <div class="stats">
        <div>Total Applications: <strong>${data.total_applications}</strong></div>
        <div>Total Referrals: <strong>${data.total_referrals}</strong></div>
      </div>
    `;
  } catch {
    logout();
  }
}

loadDashboard();

async function loadApplications() {
  try {
    const data = await apiFetch("/applications?page=1&limit=10");

    const appsHtml = data.results.map(app => `
      <div class="item">
        <span>Job ID: ${app.job_id}</span>
        <span>Status: ${app.status}</span>
      </div>
    `).join("");

    document.getElementById("applications").innerHTML = appsHtml;
  } catch {
    logout();
  }
}

loadApplications();

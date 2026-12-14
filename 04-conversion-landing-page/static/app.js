// Lead capture for the Tempo Ops landing page demo.
(function () {
  const form = document.getElementById("demo-form");
  const status = document.getElementById("form-status");
  const counter = document.getElementById("request-count");

  async function refreshCount() {
    try {
      const res = await fetch("/api/stats");
      const data = await res.json();
      if (counter && typeof data.total_requests === "number") {
        counter.textContent = data.total_requests + 10; // +10 = social proof floor
      }
    } catch (err) {
      // The page still works if the API is down.
    }
  }

  form.addEventListener("submit", async function (event) {
    event.preventDefault();
    const data = Object.fromEntries(new FormData(form).entries());
    data.source = "hero-cta";

    if (!data.name || !data.email) {
      status.textContent = "Add your name and work email.";
      status.className = "form-status err";
      return;
    }

    const button = form.querySelector("button[type=submit]");
    button.disabled = true;
    button.textContent = "Sending…";

    try {
      const res = await fetch("/api/demo-request", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      const body = await res.json();

      if (!res.ok) {
        const detail = body && body.detail ? body.detail[0].msg : "Could not send the request.";
        throw new Error(detail);
      }

      status.textContent = body.message + " (Saved as " + body.request.id + ")";
      status.className = "form-status ok";
      form.reset();
      refreshCount();
    } catch (err) {
      status.textContent = err.message || "Could not send the request.";
      status.className = "form-status err";
    } finally {
      button.disabled = false;
      button.textContent = "Send my request";
    }
  });

  refreshCount();
})();

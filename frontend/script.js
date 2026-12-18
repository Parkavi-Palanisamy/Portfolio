document.addEventListener("DOMContentLoaded", () => {
  const menuToggle = document.getElementById("menuToggle");
  const navLinks = document.getElementById("navLinks");

  menuToggle?.addEventListener("click", () => {
    navLinks.classList.toggle("open");
  });

  navLinks?.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => navLinks.classList.remove("open"));
  });

  // Scroll Reveal
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) entry.target.classList.add("visible");
      });
    },
    { threshold: 0.12 }
  );

  document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

  // Active nav highlight
  const sections = document.querySelectorAll("section[id]");
  const anchors = document.querySelectorAll(".nav-links a");

  window.addEventListener("scroll", () => {
    let activeId = "";
    sections.forEach((sec) => {
      if (window.scrollY >= sec.offsetTop - 160) activeId = sec.id;
    });
    anchors.forEach((a) => {
      a.classList.toggle("active", a.getAttribute("href") === `#${activeId}`);
    });
  });

  // Contact form
  const form = document.getElementById("contactForm");
  const status = document.getElementById("formStatus");
  const btn = document.getElementById("submitBtn");

  form?.addEventListener("submit", async (e) => {
    e.preventDefault();
    status.textContent = "";
    status.className = "form-status";
    btn.disabled = true;
    btn.textContent = "Sending...";

    try {
      const res = await fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: document.getElementById("name").value,
          email: document.getElementById("email").value,
          subject: document.getElementById("subject").value,
          message: document.getElementById("message").value,
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Unable to send message.");
      status.textContent = data.message;
      status.classList.add("success");
      form.reset();
    } catch (err) {
      status.textContent = err.message;
      status.classList.add("error");
    } finally {
      btn.disabled = false;
      btn.innerHTML = "Send Message &#8599;";
    }
  });
});
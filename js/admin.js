function adminLogin() {
  const user = document.getElementById("adminUser").value.trim();
  const pass = document.getElementById("adminPass").value.trim();
  const msg = document.getElementById("loginMsg");

  if (user === "admin" && pass === "12345") {
    document.getElementById("loginSection").style.display = "none";
    document.getElementById("adminPanel").style.display = "block";
    msg.textContent = "";
    loadCompanies();
  } else {
    msg.textContent = "Sai tài khoản hoặc mật khẩu!";
    msg.style.color = "red";
  }
}

function addCompany() {
  const name = document.getElementById("companyName").value.trim();
  const desc = document.getElementById("companyDesc").value.trim();
  const skills = document.getElementById("companySkills").value.trim();
  const salary = document.getElementById("companySalary").value.trim();

  if (!name || !desc || !skills || !salary) {
    alert("Vui lòng nhập đầy đủ thông tin!");
    return;
  }

  const newCompany = {
    name,
    desc,
    skills: skills.split(",").map(s => s.trim()),
    salary
  };

  let companies = JSON.parse(localStorage.getItem("companies") || "[]");
  companies.push(newCompany);
  localStorage.setItem("companies", JSON.stringify(companies));

  loadCompanies();
  alert("✅ Doanh nghiệp đã được thêm!");
  document.getElementById("companyName").value = "";
  document.getElementById("companyDesc").value = "";
  document.getElementById("companySkills").value = "";
  document.getElementById("companySalary").value = "";
}

function loadCompanies() {
  const companies = JSON.parse(localStorage.getItem("companies") || "[]");
  const tbody = document.getElementById("companyList");
  tbody.innerHTML = "";
  companies.forEach(c => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${c.name}</td>
      <td>${c.desc}</td>
      <td>${c.skills.join(", ")}</td>
      <td>${c.salary}</td>
    `;
    tbody.appendChild(tr);
  });
}

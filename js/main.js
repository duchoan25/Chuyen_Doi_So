// ===== AUTH (người dùng bình thường) =====
function register(e){
  e.preventDefault();
  const name = document.getElementById('regUser').value.trim();
  const email = document.getElementById('regEmail').value.trim();
  const pass = document.getElementById('regPass').value.trim();
  if(!name||!email||!pass){ alert('Vui lòng điền đủ thông tin'); return; }
  // lưu user đơn giản (demo)
  localStorage.setItem('user_profile', JSON.stringify({name,email,pass}));
  alert('Đăng ký thành công!');
  location.href = 'login.html';
}

function login(e){
  e.preventDefault();
  const user = document.getElementById('loginUser').value.trim();
  const pass = document.getElementById('loginPass').value.trim();
  const p = JSON.parse(localStorage.getItem('user_profile')||'null');
  if(p && (p.name === user || p.email === user) && p.pass === pass){
    localStorage.setItem('user_logged', 'true');
    localStorage.setItem('user_name', p.name);
    location.href = 'index.html';
  } else {
    alert('Thông tin đăng nhập không đúng!');
  }
}

function updateNavAuthAreas(){
  const auth = localStorage.getItem('user_logged') === 'true';
  const name = localStorage.getItem('user_name') || '';
  const elements = ['nav-auth','nav-auth-sm','nav-auth-search','nav-auth-area'];
  elements.forEach(id=>{
    const el = document.getElementById(id);
    if(!el) return;
    el.innerHTML = auth ? `<div class="d-flex align-items-center gap-2"><span class="text-muted small">Xin chào, <strong>${escapeHtml(name)}</strong></span> <a class="btn btn-sm btn-outline-danger ms-2" href="#" onclick="logoutUser()">Đăng xuất</a></div>` : `<a class="btn btn-sm btn-glossy-primary" href="login.html">Đăng nhập</a>`;
  })
}
function logoutUser(){
  localStorage.removeItem('user_logged');
  localStorage.removeItem('user_name');
  location.href = 'index.html';
}
window.addEventListener('DOMContentLoaded',()=>{
  updateNavAuthAreas();
  // hiển thị last score ở trang chủ nếu có
  const last = JSON.parse(localStorage.getItem('last_skill')||'null');
  if(last && document.getElementById('displayScore')){
    document.getElementById('displayScore').textContent = `${last.avg}/10`;
  }
});

// ===== Applications (ứng tuyển) =====
function submitApplication(){
  const company = document.getElementById('applyCompany').value.trim();
  const fileInput = document.getElementById('cvFile');
  if(!company){ alert('Nhập tên doanh nghiệp'); return; }
  let fileName = '';
  if(fileInput && fileInput.files && fileInput.files[0]) fileName = fileInput.files[0].name;
  const applications = JSON.parse(localStorage.getItem('applications')||'[]');
  const applicant = JSON.parse(localStorage.getItem('user_profile')||'null') || {name:'Khách', email:''};
  applications.push({company, applicant, fileName, note: '', date: new Date().toISOString()});
  localStorage.setItem('applications', JSON.stringify(applications));
  document.getElementById('applyResult').innerHTML = `<div class="alert alert-success">Gửi hồ sơ thành công cho <strong>${escapeHtml(company)}</strong> ${fileName?`(file: ${escapeHtml(fileName)})`:''}</div>`;
  // clear
  if(fileInput) fileInput.value = '';
  document.getElementById('applyCompany').value = '';
}

// quick apply form
function quickApply(){
  const company = document.getElementById('applyCompany').value.trim();
  const name = document.getElementById('appName').value.trim();
  const email = document.getElementById('appEmail').value.trim();
  const note = document.getElementById('appNote').value.trim();
  if(!company || !name || !email){ alert('Vui lòng điền tên, email và tên công ty'); return; }
  const applications = JSON.parse(localStorage.getItem('applications')||'[]');
  applications.push({company, applicant:{name,email}, fileName:'', note, date:new Date().toISOString()});
  localStorage.setItem('applications', JSON.stringify(applications));
  document.getElementById('applyResult').innerHTML = `<div class="alert alert-success">Ứng tuyển nhanh thành công tới <strong>${escapeHtml(company)}</strong></div>`;
  // clear
  document.getElementById('appName').value = '';
  document.getElementById('appEmail').value = '';
  document.getElementById('appNote').value = '';
  document.getElementById('applyCompany').value = '';
}

// utility
function escapeHtml(unsafe){ return String(unsafe).replace(/[&<>"']/g, m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#039;'}[m])); }

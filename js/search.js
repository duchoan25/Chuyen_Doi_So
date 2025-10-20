function performSearch(){
  const q = (document.getElementById('searchInput').value||'').toLowerCase().trim();
  const salaryFilter = document.getElementById('salaryFilter').value;
  const companies = JSON.parse(localStorage.getItem('companies')||'[]');

  const results = companies.filter(c=>{
    const matchName = c.name.toLowerCase().includes(q);
    const matchSkill = c.skills.join(' ').toLowerCase().includes(q);
    let salaryOK = true;
    if(salaryFilter === 'lt5') salaryOK = (c.salary > 0 ? c.salary < 5 : true);
    if(salaryFilter === '5-10') salaryOK = (c.salary >=5 && c.salary <= 10);
    if(salaryFilter === 'gt10') salaryOK = (c.salary > 10);
    return (q === '' || matchName || matchSkill) && salaryOK;
  });

  const box = document.getElementById('resultsArea');
  if(results.length === 0){ box.innerHTML = '<p class="text-muted">Không tìm thấy doanh nghiệp phù hợp.</p>'; return; }
  let html = '<div class="row g-3">';
  results.forEach((c, idx)=>{
    html += `<div class="col-md-6">
      <div class="card p-3 shadow-soft">
        <div class="d-flex justify-content-between">
          <h5>${escapeHtml(c.name)}</h5>
          <div class="text-end text-muted small">${escapeHtml(c.salary ? c.salary + 'M' : '')}</div>
        </div>
        <p class="text-muted mb-1">${escapeHtml(c.desc || '')}</p>
        <p class="mb-1"><strong>Kỹ năng yêu cầu:</strong> ${escapeHtml(c.skills.join(', '))}</p>
        <div class="d-flex gap-2 mt-2">
          <button class="btn btn-sm btn-glossy-primary" onclick="applyToCompany('${encodeURIComponent(c.name)}')">Ứng tuyển</button>
          <button class="btn btn-sm btn-outline-secondary" onclick="viewDetails(${idx})">Xem chi tiết</button>
        </div>
      </div>
    </div>`;
  });
  html += '</div>';
  box.innerHTML = html;
}

function viewDetails(idx){
  const companies = JSON.parse(localStorage.getItem('companies')||'[]');
  const c = companies[idx];
  if(!c) return;
  alert(`Doanh nghiệp: ${c.name}\nMức lương: ${c.salary || '—'} triệu\nKỹ năng: ${c.skills.join(', ')}\nMô tả: ${c.desc || '—'}`);
}

function applyToCompany(companyNameEncoded){
  const companyName = decodeURIComponent(companyNameEncoded);
  // chuyển tới trang upload và điền sẵn tên công ty
  localStorage.setItem('apply_target', companyName);
  window.location.href = 'upload.html';
}

// on load: prefill applyCompany if present
window.addEventListener('DOMContentLoaded', ()=>{
  const target = localStorage.getItem('apply_target');
  if(target && document.getElementById('applyCompany')) {
    document.getElementById('applyCompany').value = target;
    localStorage.removeItem('apply_target');
  }
});

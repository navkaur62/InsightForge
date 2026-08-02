/* InsightForge v3.0 — script.js */
document.addEventListener('DOMContentLoaded', function () {

  const dropZone   = document.getElementById('drop-zone');
  const fileInput  = document.getElementById('file-input');
  const browseBtn  = document.getElementById('browse-btn');
  const uploadBtn  = document.getElementById('upload-btn');
  const fileChosen = document.getElementById('file-chosen');
  const form       = document.getElementById('upload-form');
  const overlay    = document.getElementById('overlay');
  const overlayMsg = document.getElementById('overlay-msg');

  const messages = [
    'Reading dataset…','Cleaning data…','Computing statistics…',
    'Generating charts…','Extracting insights…','Building PDF report…','Almost done…'
  ];

  if (browseBtn) browseBtn.addEventListener('click', () => fileInput.click());
  if (dropZone)  dropZone.addEventListener('click', () => fileInput.click());

  if (dropZone) {
    dropZone.addEventListener('dragover',  e => { e.preventDefault(); dropZone.classList.add('dragover'); });
    dropZone.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));
    dropZone.addEventListener('drop', e => {
      e.preventDefault(); dropZone.classList.remove('dragover');
      if (e.dataTransfer.files.length) setFile(e.dataTransfer.files[0]);
    });
  }

  if (fileInput) fileInput.addEventListener('change', function () {
    if (this.files.length) setFile(this.files[0]);
  });

  function setFile(f) {
    const ext = f.name.split('.').pop().toLowerCase();
    if (!['csv','xlsx','xls'].includes(ext)) {
      alert('Only CSV and Excel files are supported.');
      return;
    }
    if (fileChosen) { fileChosen.textContent = '✔ ' + f.name + '  (' + (f.size/1024).toFixed(1) + ' KB)'; fileChosen.style.display = ''; }
    if (uploadBtn)  { uploadBtn.disabled = false; uploadBtn.innerHTML = '<i class="bi bi-cpu"></i> Analyze: ' + f.name; }
  }

  if (form) form.addEventListener('submit', function () {
    if (overlay) overlay.style.display = 'flex';
    if (uploadBtn) { uploadBtn.disabled = true; uploadBtn.innerHTML = '<i class="bi bi-hourglass-split"></i> Analyzing…'; }
    let i = 0;
    if (overlayMsg) setInterval(() => { overlayMsg.textContent = messages[i++ % messages.length]; }, 1800);
  });

  // Auto dismiss alerts
  setTimeout(() => {
    document.querySelectorAll('.alert').forEach(el => {
      el.style.transition = 'opacity .5s'; el.style.opacity = '0';
      setTimeout(() => el.remove(), 500);
    });
  }, 5000);
});

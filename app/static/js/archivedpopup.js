const archivedBtn = document.getElementById('archived-btn');
const archivedPopup = document.getElementById('archived-popup');

archivedBtn.addEventListener('click', () => {
  archivedPopup.style.display = 'block';
});

window.addEventListener('click', (e) => {
  if (e.target === archivedPopup) {
    archivedPopup.style.display = 'none';
  }
});

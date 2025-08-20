const loginBtn = document.getElementById('login-btn');
const registerBtn = document.getElementById('register-btn');
const loginPopup = document.getElementById('login-popup');
const registerPopup = document.getElementById('register-popup');
const toRegister = document.getElementById('to-register');
const toLogin = document.getElementById('to-login');

// Show login popup
loginBtn.addEventListener('click', () => {
    loginPopup.style.display = 'block';
    registerPopup.style.display = 'none';
});

// Show register popup
registerBtn.addEventListener('click', () => {
    registerPopup.style.display = 'block';
    loginPopup.style.display = 'none';
});

// Switch from login to register
toRegister.addEventListener('click', () => {
    loginPopup.style.display = 'none';
    registerPopup.style.display = 'block';
});

// Switch from register to login
toLogin.addEventListener('click', () => {
    registerPopup.style.display = 'none';
    loginPopup.style.display = 'block';
});

// Close popups when clicking outside
window.addEventListener('click', (e) => {
    if (e.target === loginPopup) {
        loginPopup.style.display = 'none';
    }
    if (e.target === registerPopup) {
        registerPopup.style.display = 'none';
    }
});

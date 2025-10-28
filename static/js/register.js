// Registration page logic

const userRegForm = document.getElementById('userRegForm');
const doctorRegForm = document.getElementById('doctorRegForm');
const userRegBtn = document.getElementById('userRegBtn');
const doctorRegBtn = document.getElementById('doctorRegBtn');

userRegBtn.addEventListener('click', () => {
    userRegForm.classList.remove('hidden');
    doctorRegForm.classList.add('hidden');
    userRegBtn.className = 'btn btn-primary';
    doctorRegBtn.className = 'btn btn-outline';
});

doctorRegBtn.addEventListener('click', () => {
    doctorRegForm.classList.remove('hidden');
    userRegForm.classList.add('hidden');
    doctorRegBtn.className = 'btn btn-primary';
    userRegBtn.className = 'btn btn-outline';
});

// User Registration
userRegForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const name = document.getElementById('userName').value;
    const email = document.getElementById('userEmail').value;
    const password = document.getElementById('userPassword').value;
    const anonymous_username = document.getElementById('anonymousUsername').value;

    try {
        const data = await HeartHeal.apiRequest('/auth/register/user', {
            method: 'POST',
            body: JSON.stringify({ name, email, password, anonymous_username })
        });

        HeartHeal.setToken(data.access_token);
        HeartHeal.setUserData(data.user);

        HeartHeal.showSuccess('Registration successful! Redirecting...');

        setTimeout(() => {
            window.location.href = '/dashboard';
        }, 1500);
    } catch (error) {
        HeartHeal.showError(error.message || 'Registration failed');
    }
});

// Doctor Registration
doctorRegForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const name = document.getElementById('doctorName').value;
    const email = document.getElementById('doctorEmail').value;
    const password = document.getElementById('doctorPassword').value;
    const specialization = document.getElementById('specialization').value;
    const license_number = document.getElementById('licenseNumber').value;

    try {
        const data = await HeartHeal.apiRequest('/auth/register/doctor', {
            method: 'POST',
            body: JSON.stringify({ name, email, password, specialization, license_number })
        });

        HeartHeal.showSuccess('Registration successful! Please wait for admin verification.');

        setTimeout(() => {
            window.location.href = '/login';
        }, 2000);
    } catch (error) {
        HeartHeal.showError(error.message || 'Registration failed');
    }
});

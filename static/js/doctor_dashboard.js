// Doctor Dashboard logic
if (!HeartHeal.requireAuth()) {
    throw new Error('Not authenticated');
}

// Load dashboard data
async function loadDashboard() {
    try {
        const data = await HeartHeal.apiRequest('/doctor/dashboard');
        
        document.getElementById('totalConsultations').textContent = data.total_consultations;
        document.getElementById('upcomingCount').textContent = data.upcoming_appointments.length;
        document.getElementById('doctorRating').textContent = data.rating.toFixed(1);
        
        // Load upcoming appointments
        loadUpcomingAppointments(data.upcoming_appointments);
        
        // Load all appointments
        loadAllAppointments();
    } catch (error) {
        HeartHeal.showError('Failed to load dashboard');
    }
}

// Load upcoming appointments
function loadUpcomingAppointments(appointments) {
    const container = document.getElementById('upcomingAppointments');
    
    if (appointments.length === 0) {
        container.innerHTML = '<p style="color: var(--gray-600);">No upcoming appointments</p>';
        return;
    }
    
    container.innerHTML = appointments.map(apt => `
        <div style="border-bottom: 1px solid var(--gray-200); padding: 1rem 0;">
            <p style="font-weight: 600; color: var(--primary-navy);">${apt.user_name}</p>
            <p style="font-size: 0.875rem; color: var(--gray-600); margin: 0.25rem 0;">
                ${HeartHeal.formatDate(apt.scheduled_time)}
            </p>
            <span class="badge badge-${apt.status === 'confirmed' ? 'success' : 'warning'}">
                ${apt.status}
            </span>
        </div>
    `).join('');
}

// Load all appointments
async function loadAllAppointments() {
    try {
        const data = await HeartHeal.apiRequest('/doctor/appointments');
        const container = document.getElementById('allAppointments');
        
        if (data.appointments.length === 0) {
            container.innerHTML = '<p style="color: var(--gray-600);">No appointments yet</p>';
            return;
        }
        
        container.innerHTML = data.appointments.slice(0, 5).map(apt => `
            <div style="border-bottom: 1px solid var(--gray-200); padding: 1rem 0;">
                <div class="flex justify-between items-center">
                    <div>
                        <p style="font-weight: 600;">${apt.user_name}</p>
                        <p style="font-size: 0.875rem; color: var(--gray-600);">
                            ${HeartHeal.formatDate(apt.scheduled_time)}
                        </p>
                    </div>
                    <div>
                        <span class="badge badge-${getStatusBadge(apt.status)}">${apt.status}</span>
                        <button class="btn btn-sm btn-outline" onclick="viewAppointment('${apt.id}')">
                            View
                        </button>
                    </div>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Failed to load appointments');
    }
}

// Get status badge color
function getStatusBadge(status) {
    switch(status) {
        case 'confirmed': return 'success';
        case 'completed': return 'primary';
        case 'cancelled': return 'error';
        default: return 'warning';
    }
}

// View appointment details
async function viewAppointment(appointmentId) {
    try {
        const data = await HeartHeal.apiRequest('/doctor/appointments');
        const appointment = data.appointments.find(a => a.id === appointmentId);
        
        if (!appointment) return;
        
        const details = document.getElementById('appointmentDetails');
        details.innerHTML = `
            <div style="margin-bottom: 1.5rem;">
                <p><strong>Patient:</strong> ${appointment.user_name}</p>
                <p><strong>Date & Time:</strong> ${HeartHeal.formatDate(appointment.scheduled_time)}</p>
                <p><strong>Status:</strong> <span class="badge badge-${getStatusBadge(appointment.status)}">${appointment.status}</span></p>
                ${appointment.notes ? `<p><strong>Notes:</strong> ${appointment.notes}</p>` : ''}
            </div>
            
            <div class="form-group">
                <label class="form-label">Update Status</label>
                <select class="form-select" id="appointmentStatus">
                    <option value="pending" ${appointment.status === 'pending' ? 'selected' : ''}>Pending</option>
                    <option value="confirmed" ${appointment.status === 'confirmed' ? 'selected' : ''}>Confirmed</option>
                    <option value="completed" ${appointment.status === 'completed' ? 'selected' : ''}>Completed</option>
                    <option value="cancelled" ${appointment.status === 'cancelled' ? 'selected' : ''}>Cancelled</option>
                </select>
            </div>
            
            <button class="btn btn-primary" onclick="updateAppointmentStatus('${appointmentId}')" style="width: 100%;">
                Update Status
            </button>
        `;
        
        HeartHeal.openModal('appointmentModal');
    } catch (error) {
        HeartHeal.showError('Failed to load appointment details');
    }
}

// Update appointment status
async function updateAppointmentStatus(appointmentId) {
    const status = document.getElementById('appointmentStatus').value;
    
    try {
        await HeartHeal.apiRequest(`/doctor/appointments/${appointmentId}/status`, {
            method: 'PUT',
            body: JSON.stringify({ status })
        });
        
        HeartHeal.showSuccess('Appointment status updated!');
        HeartHeal.closeModal('appointmentModal');
        loadDashboard();
    } catch (error) {
        HeartHeal.showError('Failed to update status');
    }
}

// Update availability
document.getElementById('availabilityForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const slotsText = document.getElementById('availabilitySlots').value;
    
    try {
        const availability = JSON.parse(slotsText);
        
        await HeartHeal.apiRequest('/doctor/availability', {
            method: 'POST',
            body: JSON.stringify({ availability })
        });
        
        HeartHeal.showSuccess('Availability updated!');
        HeartHeal.closeModal('availabilityModal');
    } catch (error) {
        HeartHeal.showError('Invalid JSON format or update failed');
    }
});

// Load profile
async function loadProfile() {
    try {
        const data = await HeartHeal.apiRequest('/doctor/profile');
        alert(`Profile:\nName: ${data.doctor.name}\nEmail: ${data.doctor.email}\nSpecialization: ${data.doctor.specialization}\nVerified: ${data.doctor.is_verified}`);
    } catch (error) {
        HeartHeal.showError('Failed to load profile');
    }
}

// Initialize
loadDashboard();

// Make functions global
window.viewAppointment = viewAppointment;
window.updateAppointmentStatus = updateAppointmentStatus;
window.loadProfile = loadProfile;

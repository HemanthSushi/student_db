// Confirmation Modal Logic for Delete Actions
document.addEventListener('DOMContentLoaded', function() {
    const deleteForms = document.querySelectorAll('.delete-form');
    deleteForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            e.preventDefault(); // Stop immediate submission
            const studentName = this.getAttribute('data-name');
            // Standard confirm dialog as per "Vanilla JS" requirement
            const confirmed = confirm(`Are you sure you want to delete student: ${studentName}? This action cannot be undone.`);
            if (confirmed) {
                this.submit(); // Proceed if confirmed
            }
        });
    });
});
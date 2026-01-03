document.addEventListener('DOMContentLoaded', function() {
    const statusDropdowns = document.querySelectorAll('.status-dropdown');
    
    statusDropdowns.forEach(dropdown => {
        // Store initial value
        dropdown.dataset.previousStatus = dropdown.value;

        dropdown.addEventListener('change', function() {
            const taskId = this.dataset.taskId;
            const newStatus = this.value;
            // Get token safely
            const csrfInput = document.querySelector('[name=csrfmiddlewaretoken]');
            const csrfToken = csrfInput ? csrfInput.value : '';
            
            if (!csrfToken) {
                console.error("CSRF Token not found!");
                return;
            }

            // Disable dropdown to show processing
            this.disabled = true;
            this.style.opacity = '0.5';
            
            fetch(`/api/tasks/${taskId}/update_status/`, {
                method: 'PATCH',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': csrfToken
                },
                body: JSON.stringify({ status: newStatus })
            })
            .then(response => {
                if (response.ok) {
                    return response.json();
                }
                throw new Error('Network response was not ok');
            })
            .then(data => {
                // Success: Just re-enable
                this.disabled = false;
                this.style.opacity = '1';
                
                // Show temporary success checkmark
                const successMsg = document.createElement('span');
                successMsg.textContent = ' ✓ Saved';
                successMsg.style.color = 'green';
                successMsg.style.fontWeight = 'bold';
                successMsg.style.marginLeft = '10px';
                
                this.parentNode.insertBefore(successMsg, this.nextSibling);
                setTimeout(() => successMsg.remove(), 2000);
                
                // Update previous status to current
                this.dataset.previousStatus = newStatus;
            })
            .catch(error => {
                console.error('Error:', error);
                // Revert to previous value
                this.value = this.dataset.previousStatus;
                this.disabled = false;
                this.style.opacity = '1';
                alert('Failed to update status');
            });
        });
    });
});
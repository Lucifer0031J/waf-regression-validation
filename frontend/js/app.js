document.addEventListener('DOMContentLoaded', () => {
    // UI Elements
    const btnNewScan = document.getElementById('btn-new-scan');
    const modal = document.getElementById('scan-modal');
    const btnCloseModal = document.getElementById('btn-close-modal');
    const btnSubmitScan = document.getElementById('btn-submit-scan');
    
    // Modal Logic
    btnNewScan.addEventListener('click', () => {
        modal.classList.remove('hidden');
    });
    
    btnCloseModal.addEventListener('click', () => {
        modal.classList.add('hidden');
    });
    
    // Simulate API Call for Scan
    btnSubmitScan.addEventListener('click', () => {
        const url = document.getElementById('scan-url').value;
        if(!url) {
            alert('Please enter a target URL');
            return;
        }
        
        btnSubmitScan.innerHTML = 'Initiating...';
        btnSubmitScan.disabled = true;
        
        // Simulate network delay
        setTimeout(() => {
            modal.classList.add('hidden');
            btnSubmitScan.innerHTML = 'Initiate Crawl';
            btnSubmitScan.disabled = false;
            
            // Add a pending row to the table
            addRunRow(url);
        }, 1500);
    });
    
    function addRunRow(url) {
        const tbody = document.getElementById('runs-table-body');
        // Clear "Loading..." if present
        if(tbody.innerHTML.includes('Loading runs...')) {
            tbody.innerHTML = '';
        }
        
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>#1042</td>
            <td>${url}</td>
            <td><span style="color: var(--warning)">RUNNING</span></td>
            <td>OWASP CRS</td>
            <td>Just now</td>
            <td><button class="btn" style="padding: 6px 12px; font-size: 0.8rem; background: rgba(255,255,255,0.1); color: white;">View</button></td>
        `;
        tbody.prepend(tr);
    }
});

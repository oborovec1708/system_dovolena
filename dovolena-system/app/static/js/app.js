function showToast(zprava, typ = 'success') {
    // 1. Najdeme nebo vytvoříme kontejner pro notifikace
    let container = document.querySelector('.toast-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'toast-container';
        document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    toast.className = `toast toast-${typ}`; 
    const ikona = typ === 'success' ? '✅ ' : '❌ ';
    toast.innerHTML = `<strong>${ikona}</strong> ${zprava}`;

    container.appendChild(toast);

    setTimeout(() => {
        toast.classList.add('show');
    }, 10);

    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 400); 
    }, 4000);
}

/**
 * Potvrzovací okno
 */
async function showConfirm(zprava, tlacitkoText = "Potvrdit") {
    return new Promise((resolve) => {
        const overlay = document.createElement('div');
        overlay.className = 'modal-overlay';
        overlay.innerHTML = `
            <div class="modal-content">
                <h3 style="margin-bottom: 15px; color: var(--color-accent);">Potvrzení akce</h3>
                <p style="margin-bottom: 10px;">${zprava}</p>
                <div class="modal-buttons">
                    <button class="modal-btn modal-cancel">Zrušit</button>
                    <button class="modal-btn modal-confirm">${tlacitkoText}</button>
                </div>
            </div>
        `;
        document.body.appendChild(overlay);

        setTimeout(() => overlay.classList.add('active'), 10);

        overlay.querySelector('.modal-confirm').onclick = () => {
            overlay.classList.remove('active');
            setTimeout(() => { overlay.remove(); resolve(true); }, 300);
        };

        overlay.querySelector('.modal-cancel').onclick = () => {
            overlay.classList.remove('active');
            setTimeout(() => { overlay.remove(); resolve(false); }, 300);
        };
    });
}
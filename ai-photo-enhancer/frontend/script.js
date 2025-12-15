document.addEventListener('DOMContentLoaded', () => {
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('fileInput');
    const fileNameDisplay = document.getElementById('fileName');
    const form = document.getElementById('uploadForm');
    const submitBtn = document.getElementById('submitBtn');
    const btnText = document.getElementById('btnText');
    const loader = document.getElementById('loader');

    // Drag & Drop Visuals
    dropzone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropzone.classList.add('bg-white/10', 'border-indigo-500');
    });

    dropzone.addEventListener('dragleave', () => {
        dropzone.classList.remove('bg-white/10', 'border-indigo-500');
    });

    dropzone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropzone.classList.remove('bg-white/10', 'border-indigo-500');
        if (e.dataTransfer.files.length) {
            fileInput.files = e.dataTransfer.files;
            updateFileName();
        }
    });

    fileInput.addEventListener('change', updateFileName);

    function updateFileName() {
        if (fileInput.files.length) {
            fileNameDisplay.textContent = fileInput.files[0].name;
            fileNameDisplay.classList.add('text-indigo-300');
        }
    }

    // Form Submission
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        if (!fileInput.files.length) {
            alert('Please select an image first.');
            return;
        }

        // UI Loading State
        submitBtn.disabled = true;
        btnText.textContent = 'Processing...';
        loader.classList.remove('hidden');
        dropzone.classList.add('opacity-50', 'pointer-events-none');

        const formData = new FormData(form);

        try {
            const response = await fetch('/api/enhance', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (response.ok) {
                // Redirect to result page with params
                const params = new URLSearchParams();
                params.append('original', data.original_url);
                params.append('result', data.result_url);
                window.location.href = `/result?${params.toString()}`;
            } else {
                alert('Error: ' + (data.error || 'Unknown error occurred'));
                resetState();
            }
        } catch (error) {
            console.error(error);
            alert('An error occurred during upload.');
            resetState();
        }
    });

    function resetState() {
        submitBtn.disabled = false;
        btnText.textContent = 'Enhance Image';
        loader.classList.add('hidden');
        dropzone.classList.remove('opacity-50', 'pointer-events-none');
    }
});

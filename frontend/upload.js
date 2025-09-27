function renderUploadForm() {
    var uploadDiv = document.getElementById('upload-next') || document.getElementById('main-content');
    if (!uploadDiv) return;
    uploadDiv.innerHTML = `
        <p style='text-align:center;'>Upload another document:</p>
        <div style='text-align:center;'>
            <input type='file' id='fileInput' name='file' required style='display:inline-block;'>
            <div id='progressContainer' style='width:50%;margin:20px auto;display:none;'>
                <progress id='progressBar' value='0' max='100' style='width:100%;'></progress>
                <span id='progressText'></span>
            </div>
        </div>
    `;
    setupUploadForm();
}

document.addEventListener('DOMContentLoaded', function() {
    renderUploadForm();
});

function setupUploadForm() {
    var fileInput = document.getElementById('fileInput');
    if (!fileInput) return;
    fileInput.addEventListener('change', function(e) {
        var file = e.target.files[0];
        if (!file) return;
        var formData = new FormData();
        formData.append('file', file);
        var xhr = new XMLHttpRequest();
        xhr.open('POST', '/upload/', true);
        var progressContainer = document.getElementById('progressContainer');
        var progressBar = document.getElementById('progressBar');
        var progressText = document.getElementById('progressText');
        if (progressContainer) progressContainer.style.display = 'block';
        xhr.upload.onprogress = function(e) {
            if (e.lengthComputable) {
                var percent = Math.round((e.loaded / e.total) * 100);
                if (progressBar) progressBar.value = percent;
                if (progressText) progressText.textContent = percent + '%';
            }
        };
        xhr.onload = function() {
            if (xhr.status == 200) {
                document.getElementById('main-content').innerHTML = xhr.responseText;
                renderUploadForm();
            } else {
                alert('Upload failed.');
            }
        };
        xhr.send(formData);
    });
}

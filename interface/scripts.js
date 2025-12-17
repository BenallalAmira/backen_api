const API_URL = "http://localhost:8000/files";

// Upload
async function uploadFile() {
    const fileInput = document.getElementById("fileInput");
    const uploadResult = document.getElementById("uploadResult");
    if (!fileInput.files.length) return alert("Sélectionnez un fichier !");
    const file = fileInput.files[0];
    const formData = new FormData();
    formData.append("file", file);

    try {
        const response = await fetch(`${API_URL}/upload`, { method: "POST", body: formData });
        const data = await response.json();
        uploadResult.textContent = `Fichier "${data.object_name}" uploadé !`;
        fetchFiles();
    } catch (err) {
        uploadResult.textContent = "Erreur upload : " + err;
    }
}

// Liste fichiers
async function fetchFiles() {
    const fileList = document.getElementById("fileList");
    fileList.innerHTML = "";

    try {
        const response = await fetch(`${API_URL}/list`);
        const files = await response.json();
        files.forEach(file => {
            const li = document.createElement("li");
            li.innerHTML = `
                <span>${file.object_name} (${file.size} bytes, ${file.content_type})</span>
                <span>
                    <button onclick="downloadFile('${file.object_name}')">Télécharger</button>
                    <button onclick="deleteFile('${file.object_name}')">Supprimer</button>
                </span>
            `;
            fileList.appendChild(li);
        });
    } catch (err) {
        fileList.innerHTML = `<li>Erreur : ${err}</li>`;
    }
}

// Télécharger
function downloadFile(filename) {
    window.open(`${API_URL}/download/${filename}`, "_blank");
}

// Supprimer
async function deleteFile(filename) {
    if (!confirm(`Supprimer "${filename}" ?`)) return;
    try {
        const response = await fetch(`${API_URL}/${filename}`, { method: "DELETE" });
        const data = await response.json();
        alert(data.message);
        fetchFiles();
    } catch (err) {
        alert("Erreur suppression : " + err);
    }
}

// Initialisation
document.addEventListener("DOMContentLoaded", fetchFiles);

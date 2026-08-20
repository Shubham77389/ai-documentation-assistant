async function uploadPDF() {
    const fileInput = document.getElementById("pdfFile");
    const status = document.getElementById("uploadStatus");

    const file = fileInput.files[0];

    if (!file) {
        status.textContent = "Please select a PDF first.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    status.textContent = "⏳ Uploading...";

    try {
        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        console.log("Upload response:", data);

        if (response.ok) {
            status.textContent =
                `✅ ${data.filename} uploaded successfully! ` +
                `${data.characters_extracted} characters extracted.`;
                
            loadDocuments();

        } else {
            status.textContent =
                `❌ Upload failed: ${data.detail || "Unknown error"}`;
        }

    } catch (error) {
        console.error("Upload error:", error);

        status.textContent =
            "❌ Could not connect to the FastAPI server.";
    }
}

async function addURL() {
    const urlInput = document.getElementById("urlInput");
    const status = document.getElementById("urlStatus");

    const url = urlInput.value.trim();

    if (!url) {
        status.textContent = "Please enter a URL.";
        return;
    }

    status.textContent = "⏳ Loading URL...";

    try {
        const response = await fetch(
            `/url?url=${encodeURIComponent(url)}`,
            {
                method: "POST"
            }
        );

        const data = await response.json();

        console.log("URL response:", data);

        if (response.ok) {
            status.textContent =
                `✅ URL loaded successfully! ${data.characters_extracted} characters extracted.`;
            loadDocuments();
        } else {
            status.textContent =
                `❌ URL failed: ${data.detail || "Unknown error"}`;
        }

    } catch (error) {
        console.error("URL error:", error);

        status.textContent =
            "❌ Could not connect to the FastAPI server.";
    }
}

async function askQuestion() {
    const questionInput = document.getElementById("questionInput");
    const answerDiv = document.getElementById("answer");
    const sourcesDiv = document.getElementById("sources");
    const answerContainer = document.getElementById("answer-container");

    const question = questionInput.value.trim();

    if (!question) {
        answerDiv.textContent = "Please enter a question.";
        answerContainer.classList.remove("hidden");
        return;
    }

    // Show the answer box
    answerContainer.classList.remove("hidden");

    answerDiv.textContent = "⏳ Thinking...";
    sourcesDiv.textContent = "";

    try {
        const response = await fetch(
            `/ask?question=${encodeURIComponent(question)}`,
            {
                method: "POST"
            }
        );

        const data = await response.json();

        console.log("Ask response:", data);

        if (response.ok) {

            answerDiv.textContent = data.answer;

            const sources = data.sources || [];

            if (sources.length > 0) {
                sourcesDiv.innerHTML =
                    "<strong>Sources:</strong><br>" +
                    sources
                        .map(source => `• ${source}`)
                        .join("<br>");
            } else {
                sourcesDiv.textContent = "";
            }

        } else {
            answerDiv.textContent =
                `❌ Error: ${data.detail || "Something went wrong."}`;
        }

    } catch (error) {
        console.error("Ask error:", error);

        answerDiv.textContent =
            "❌ Could not connect to the FastAPI server.";
    }
}
async function loadDocuments() {
    const documentsDiv = document.getElementById("documents");

    try {
        const response = await fetch(
            "/documents"
        );

        const data = await response.json();

        if (data.documents.length === 0) {
            documentsDiv.textContent = "No documents loaded yet.";
            return;
        }

       documentsDiv.innerHTML = data.documents
         .map(document => `
        <div class="document-item">
            <span class="document-icon">📄</span>
            <span>${document}</span>
        </div>
         `)
            .join("");

    } catch (error) {
        console.error("Documents error:", error);
        documentsDiv.textContent =
            "Could not load documents.";
    }
}

async function clearDocuments() {
    const documentsDiv = document.getElementById("documents");

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/documents",
            {
                method: "DELETE"
            }
        );

        const data = await response.json();

        if (response.ok) {
            documentsDiv.textContent = "No documents loaded yet.";
        } else {
            documentsDiv.textContent =
                "Failed to clear documents.";
        }

    } catch (error) {
        console.error("Clear documents error:", error);
        documentsDiv.textContent =
            "Could not connect to the server.";
    }
}

function handleQuestionKey(event) {
    if (event.key === "Enter") {
        askQuestion();
    }
}
loadDocuments();
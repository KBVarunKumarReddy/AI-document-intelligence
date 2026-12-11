const API_URL = "http://127.0.0.1:8000";
let chatHistory = [];

// Upload PDF
async function uploadPDF() {
    const fileInput = document.getElementById("pdfFile");
    const status = document.getElementById("uploadStatus");

    if (!fileInput.files.length) {
        status.innerText = "Please select a PDF file.";
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    try {
        status.innerText = "Uploading PDF...";

        const response = await fetch(`${API_URL}/upload-pdf`, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Upload failed");
        }

        status.innerText = "PDF uploaded successfully!";

    } catch (error) {
        status.innerText = error.message;
    }
}

// Chat with PDF
async function sendQuestion() {
    const question = document.getElementById("question").value;
    const answer = document.getElementById("answer");

    if (!question.trim()) {
        answer.innerText = "Please enter a question.";
        return;
    }

    try {
        answer.innerText = "AI is thinking...";

        const response = await fetch(`${API_URL}/chat`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                history: chatHistory
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Chat failed");
        }

        answer.innerHTML = marked.parse(data.answer);
        chatHistory.push({
    question: question,
    answer: data.answer
});

document.getElementById("question").value = "";

    } catch (error) {
        answer.innerText = error.message;
    }
}
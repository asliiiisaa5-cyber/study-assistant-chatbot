const questionInput = document.getElementById("question");
const askButton = document.getElementById("askButton");
const answerBox = document.getElementById("answer");
const pdfInput = document.getElementById("pdfFile");

const API_URL = "http://127.0.0.1:8000";

// Ask the AI Agent a question
askButton.addEventListener("click", async function () {
  const question = questionInput.value.trim();

  if (question === "") {
    answerBox.innerText = "Please enter a question!";
    return;
  }

  answerBox.innerText = "AI Agent is thinking...";
  askButton.disabled = true;

  try {
    const response = await fetch(`${API_URL}/ask`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ question: question }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Request failed!");
    }

    answerBox.innerText = data.answer || data.error;
  } catch (error) {
    answerBox.innerText = "Something went wrong: " + error.message;
    console.log(error);
  } finally {
    askButton.disabled = false;
  }
});

// Upload a PDF
pdfInput.addEventListener("change", async function () {
  const file = pdfInput.files[0];

  if (!file) return;

  if (!file.name.toLowerCase().endsWith(".pdf")) {
    answerBox.innerText = "Please select a PDF file!";
    pdfInput.value = "";
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  answerBox.innerText = "Uploading and processing PDF...";

  try {
    const response = await fetch(`${API_URL}/upload`, {
      method: "POST",
      body: formData,
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Upload failed!");
    }

    answerBox.innerText = data.message || data.error;
  } catch (error) {
    answerBox.innerText = "PDF upload failed: " + error.message;
    console.log(error);
  }
});

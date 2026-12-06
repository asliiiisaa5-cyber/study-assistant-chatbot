// Find the HTML elements
const questionInput = document.getElementById("question");
const askButton = document.getElementById("askButton");
const answerBox = document.getElementById("answer");

// When the user clicks Ask
askButton.addEventListener("click", async function () {
  // Get the student's question
  const question = questionInput.value;

  // Check if the input is empty
  if (question.trim() === "") {
    answerBox.innerText = "Please enter a question!";
    return;
  }

  // Show loading message
  answerBox.innerText = "Thinking...";

  try {
    // Send the question to our backend
    const response = await fetch("http://127.0.0.1:8000/ask", {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        question: question,
      }),
    });

    // Convert response into JavaScript data
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Request failed!");
    }

    answerBox.innerText = data.answer || data.error;
  } catch (error) {
    answerBox.innerText = "Something went wrong!";

    console.log(error);
  }
});
const pdfInput = document.getElementById("pdfFile");

pdfInput.addEventListener("change", async function () {
  const file = pdfInput.files[0];

  if (!file) {
    return;
  }

  const formData = new FormData();

  formData.append("file", file);

  answerBox.innerText = "Uploading PDF...";

  try {
    const response = await fetch("http://127.0.0.1:8000/upload", {
      method: "POST",
      body: formData,
    });

    const data = await response.json();

    answerBox.innerText = data.message || data.error;
  } catch (error) {
    answerBox.innerText = "PDF upload failed!";
    console.log(error);
  }
});

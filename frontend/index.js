const API_URL = "http://127.0.0.1:5000/calculate";

const form = document.getElementById("calc-form");
const expressionEl = document.getElementById("expression");
const resultEl = document.getElementById("result");
const errorEl = document.getElementById("error");

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  expressionEl.textContent = "";
  resultEl.textContent = "";
  errorEl.textContent = "";

  const num1 = parseFloat(document.getElementById("num1").value);
  const num2 = parseFloat(document.getElementById("num2").value);
  const operator = document.getElementById("operator").value;

  if (Number.isNaN(num1) || Number.isNaN(num2)) {
    errorEl.textContent = "숫자만 입력할 수 있습니다.";
    return;
  }

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ num1, num2, operator })
    });

    const data = await response.json();

    if (!response.ok || data.error) {
      errorEl.textContent = data.error || "계산 중 오류가 발생했습니다.";
      return;
    }

    expressionEl.textContent = `계산식: ${num1} ${operator} ${num2}`;
    resultEl.textContent = `계산 결과: ${data.result}`;
  } catch (err) {
    errorEl.textContent = "백엔드 서버에 연결할 수 없습니다.";
  }
});
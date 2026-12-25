
const form = document.getElementById("predictionForm");

const predictButton = document.getElementById("predictButton");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const error = document.getElementById("error");
const predictedIncome = document.getElementById("predictedIncome");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    result.classList.add("hidden");
    error.classList.add("hidden");

    loading.classList.remove("hidden");
    predictButton.disabled = true;

    const params = new URLSearchParams({
        weight: document.getElementById("weight").value,
        agegap: document.getElementById("agegap").value,
        gender: document.getElementById("gender").value,
        education: document.getElementById("education").value,
        work_ref: document.getElementById("work_ref").value,
        total_hour: document.getElementById("total_hour").value,
        immigrant: document.getElementById("immigrant").value,
        marital_status: document.getElementById("marital_status").value,
        province: document.getElementById("province").value
    });

    try {

        const response = await fetch(`/predict?${params.toString()}`);

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();

        const income = Number(data.predicted_income);

        if (!Number.isFinite(income)) {
            throw new Error("Invalid prediction returned by the server.");
        }

        predictedIncome.textContent = new Intl.NumberFormat("en-CA", {
            style: "currency",
            currency: "CAD",
            maximumFractionDigits: 2
        }).format(income);

        result.classList.remove("hidden");

    } catch (err) {

        error.textContent = "Unable to generate prediction. " + err.message;
        error.classList.remove("hidden");

    } finally {

        loading.classList.add("hidden");
        predictButton.disabled = false;

    }

});

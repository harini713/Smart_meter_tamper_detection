function predict() {
    const data = {
        voltage: document.getElementById("voltage").value,
        current: document.getElementById("current").value,
        power_factor: document.getElementById("power_factor").value,
        energy_consumption_kwh: document.getElementById("energy").value
    };

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(result => {
        const box = document.getElementById("result-box");
        box.className = result.color;
        box.innerHTML = `
            <h2>${result.status}</h2>
            <p>Confidence: ${result.probability}%</p>
        `;
    });
}

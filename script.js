function submitData() {
    const text = document.getElementById("inputText").value;

    console.log("Sending:", text); // debug

    fetch('/submit', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ text: text })
    })
    .then(response => {
        console.log("Response:", response);
        return response.json();
    })
    .then(data => {
        console.log("Data:", data);
        document.getElementById("output").innerText = data.result;
    })
    .catch(error => {
        console.error("Error:", error);
    });
}
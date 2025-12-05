function send() {
    let message = document.getElementById("msg").value;
    if (message.trim() === "") return;

    let box = document.getElementById("chatbox");
    box.innerHTML += "<div><b>You:</b> " + message + "</div>";
    document.getElementById("msg").value = "";
    box.scrollTop = box.scrollHeight;

    // Send & fetch robot's response
    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
    })
    .then(res => res.json())
    .then(data => {
        box.innerHTML += "<div><b>Bot:</b> " + data.reply + "</div><br>";
        box.scrollTop = box.scrollHeight;
    })
    .catch(error => {
        console.error('Error:', error);
        box.innerHTML += "<div><b>Bot:</b> Sorry, something went wrong.</div><br>";
        box.scrollTop = box.scrollHeight;
    });
}

// Send Message with Enter key
document.getElementById("msg").addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        send();
    }
});

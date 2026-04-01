function openModal(src) {
    document.getElementById("imgModal").style.display = "block";
    document.getElementById("modalImg").src = src;
}

function closeModal() {
    document.getElementById("imgModal").style.display = "none";
}

function exportToCSV() {
    const table = document.getElementById("paymentTable");
    const rows = table.querySelectorAll("tr");
    let csv = [];
    rows.forEach(row => {
        const cols = row.querySelectorAll("td, th");
        let rowData = [];
        cols.forEach(col => rowData.push(col.innerText));
        csv.push(rowData.join(","));
    });

    const blob = new Blob([csv.join("\n")], { type: 'text/csv' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.setAttribute("href", url);
    a.setAttribute("download", "artwork_payment_records.csv");
    a.click();
}

function searchTable(event) {
    event.preventDefault();

    const input = document.getElementById("search").value.toLowerCase();
    const table = document.getElementById("paymentTable");
    const rows = table.getElementsByTagName("tbody")[0].getElementsByTagName("tr");

    let found = false;

    for (let row of rows) {
        const text = row.innerText.toLowerCase();
        if (text.includes(input)) {
            row.style.display = "";
            found = true;
        } else {
            row.style.display = "none";
        }
    }

    const message = document.getElementById("searchMessage");
    if (!found) {
        message.innerText = "No matching records found.";
    } else {
        message.innerText = "";
    }

    return false;
}

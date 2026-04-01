document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("form");
    const input = document.getElementById("search");

    form.addEventListener("submit", function (event) {
        event.preventDefault(); // 阻止默认表单提交行为

        const keyword = input.value.toLowerCase().trim();
        const rows = document.querySelectorAll("#donationTable tbody tr");

        let matchCount = 0;

        rows.forEach(row => {
            const donor = row.cells[0].textContent.toLowerCase();
            const project = row.cells[1].textContent.toLowerCase();

            if (donor.includes(keyword) || project.includes(keyword)) {
                row.style.display = "";
                matchCount++;
            } else {
                row.style.display = "none";
            }
        });

        // 可选：如果没有结果，可以提示
        const messageArea = document.getElementById("searchMessage");
        if (messageArea) {
            messageArea.textContent = matchCount === 0 ? "No matching records found." : "";
        }
    });
});

document.addEventListener("DOMContentLoaded", () => {
    const copyBtn = document.getElementById("copyBtn");
    if (copyBtn) {
        copyBtn.addEventListener("click", () => {
            const url = copyBtn.getAttribute("data-url");
            navigator.clipboard.writeText(url).then(() => {
                alert("Copied to clipboard! 🎉");
            });
        });
    }
});

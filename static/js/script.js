const highlightButton = document.querySelector("#highlightButton");
const cards = document.querySelectorAll(".material-card");

highlightButton.addEventListener("click", () => {
    cards.forEach((card, index) => {
        card.classList.toggle("is-highlighted", index < 3);
    });

    highlightButton.textContent = "Топ-3 выделены";
});

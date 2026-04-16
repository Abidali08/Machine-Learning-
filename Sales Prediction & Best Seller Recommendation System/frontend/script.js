async function predictSales() {
    const data = {
        Category: document.getElementById("category").value,
        "Sub-Category": document.getElementById("subcategory").value,
        Quantity: Number(document.getElementById("quantity").value),
        Discount: Number(document.getElementById("discount").value)
    };

    const res = await fetch("https://zany-space-memory-g7vqvgjq9x5h97g9-3000.app.github.dev/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await res.json();

    document.getElementById("result").innerText =
        "Predicted Sales: " + result.predicted_sales;
}


// document.getElementById("form").addEventListener("submit", async (e) => {
//     e.preventDefault();

//     const data = {
//         Category: document.getElementById("category").value,
//         "Sub-Category": document.getElementById("subcategory").value,
//         Quantity: Number(document.getElementById("quantity").value),
//         Discount: Number(document.getElementById("discount").value)
//     };

//     const res = await fetch("https://zany-space-memory-g7vqvgjq9x5h97g9-3000.app.github.dev/predict", {
//         method: "POST",
//         headers: {
//             "Content-Type": "application/json"
//         },
//         body: JSON.stringify(data)
//     });

//     const result = await res.json();

//     document.getElementById("result").innerText =
//         "Predicted Sales: " + result.predicted_sales;
// });

async function loadCharts() {
    const res = await fetch("https://zany-space-memory-g7vqvgjq9x5h97g9-3000.app.github.dev/chart-data");
    const data = await res.json();

    // CATEGORY DATA
    const categories = data.categories.map(item => item.Category);
    const categorySales = data.categories.map(item => item.Sales);

    new Chart(document.getElementById("categoryChart"), {
        type: "bar",
        data: {
            labels: categories,
            datasets: [{
                label: "Category Sales",
                data: categorySales,
                backgroundColor: "blue"
            }]
        }
    });

    // SUB-CATEGORY DATA
    const subcategories = data.subcategories.map(item => item["Sub-Category"]);
    const subSales = data.subcategories.map(item => item.Sales);

    new Chart(document.getElementById("subCategoryChart"), {
        type: "bar",
        data: {
            labels: subcategories,
            datasets: [{
                label: "Sub-Category Sales",
                data: subSales,
                backgroundColor: "green"
            }]
        }
    });
}

// Run on page load
loadCharts();
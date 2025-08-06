document.getElementById("predict-btn").addEventListener("click", function() {
    let rainfall = document.getElementById("rainfall").value;
    
    // Get selected land cover classes
    let landCover = {
        "land_cover_2.0": document.getElementById("landCover2").checked ? 1 : 0,
        "land_cover_8.0": document.getElementById("landCover8").checked ? 1 : 0,
        "land_cover_9.0": document.getElementById("landCover9").checked ? 1 : 0,
        "land_cover_10.0": document.getElementById("landCover10").checked ? 1 : 0,
        "land_cover_12.0": document.getElementById("landCover12").checked ? 1 : 0,
        "land_cover_13.0": document.getElementById("landCover13").checked ? 1 : 0,
        "land_cover_14.0": document.getElementById("landCover14").checked ? 1 : 0
    };

    let requestData = {
        "rainfall": parseFloat(rainfall),
        ...landCover  // Spread operator to merge land cover values
    };

    fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(requestData)
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("prediction-result").innerHTML = `
            <h3>Predicted Forest Cover: ${data.predicted_forest_cover.toFixed(4)}</h3>
            <h4>Recommended Trees: ${data.recommended_trees.join(", ")}</h4>
        `;
    })
    .catch(error => {
        console.error("Error:", error);
        document.getElementById("prediction-result").innerHTML = "<h3>Error fetching data!</h3>";
    });
});


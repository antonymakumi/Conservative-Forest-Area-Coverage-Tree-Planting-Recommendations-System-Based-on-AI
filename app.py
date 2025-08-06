from flask import Flask, request, jsonify
from flask_cors import CORS  # Import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# 🌳 Tree recommendations based on land cover class
TREE_RECOMMENDATIONS = {
    "land_cover_2.0": ["Mahogany", "Teak", "Ebony", "Iroko"],  # Evergreen Broadleaf Forest
    "land_cover_8.0": ["Acacia", "Baobab", "Shea Tree"],  # Woody Savannas
    "land_cover_9.0": ["Baobab", "Mango", "Cashew"],  # Savannas
    "land_cover_10.0": ["Bamboo", "Eucalyptus", "Pine"],  # Grasslands
    "land_cover_12.0": ["Mango", "Avocado", "Cashew"],  # Croplands
    "land_cover_13.0": ["Ornamental Trees", "Coconut", "Neem"],  # Urban and Built-up
    "land_cover_14.0": ["Shea Tree", "Acacia", "Eucalyptus"]  # Cropland/Natural Vegetation Mosaic
}

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json  # Get JSON data from request
        
        # Extract rainfall and land cover classes
        rainfall = data.get("rainfall", 0)
        land_cover_classes = [key for key, value in data.items() if key.startswith("land_cover") and value == 1]

        # 🎯 Dummy AI model: Example formula for predicted forest cover
        predicted_forest_cover = min(1, max(0, 0.02 * rainfall + 0.1 * len(land_cover_classes)))

        # 🌳 Get tree recommendations based on selected land cover classes
        recommended_trees = []
        for lc in land_cover_classes:
            recommended_trees.extend(TREE_RECOMMENDATIONS.get(lc, []))
        recommended_trees = list(set(recommended_trees))  # Remove duplicates

        # ✅ Return JSON response
        return jsonify({
            "predicted_forest_cover": predicted_forest_cover,
            "recommended_trees": recommended_trees
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)

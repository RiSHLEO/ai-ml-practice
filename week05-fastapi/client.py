import httpx

houses = [
    {"OverallQual": 7, "YearBuilt": 2003, "GrLivArea": 1710, "GarageCars": 2, "TotalBsmtSF": 856, "Neighborhood": "CollgCr", "KitchenQual": "Gd"},
    {"OverallQual": 7, "YearBuilt": 2003, "GrLivArea": 2500, "GarageCars": 2, "TotalBsmtSF": 856, "Neighborhood": "CollgCr", "KitchenQual": "Gd"},
    {"OverallQual": 7, "YearBuilt": 2003, "GrLivArea": 1710, "GarageCars": 2, "TotalBsmtSF": 856, "Neighborhood": "Mars", "KitchenQual": "Gd"},
]

for house in houses:
    response = httpx.post("http://127.0.0.1:8000/predict", json=house,)
    if response.status_code == 200:
        print(response.json()["price"])
    else:
        print(response.status_code, response.json()["detail"])

def predict():

    print("\nSTARTUP RISK PREDICTOR")

    funding = float(input("Funding (Million $): "))
    years = int(input("Years Active: "))

    risk = 0

    if funding < 5:
        risk += 40

    if years < 2:
        risk += 40

    if risk >= 60:
        print("\nRisk Level: HIGH")

    elif risk >= 30:
        print("\nRisk Level: MEDIUM")

    else:
        print("\nRisk Level: LOW")
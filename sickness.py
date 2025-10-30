

print("=== Welcome to HealthCheck USSD Service ===\n")


print("Please select your symptoms:")
print("1. Fever, headache, and fatigue")
print("2. Cough, sore throat, and chest pain")
print("3. Stomach pain, diarrhea, and nausea")
print("4. Joint pain, skin rash, and red eyes")


choice = input("\nEnter your option (1–4): ")

print("\n--- Possible Diseases ---")


if choice == "1":
    print("Malaria, Typhoid Fever, Influenza")
elif choice == "2":
    print("Common Cold, COVID-19, Pneumonia")
elif choice == "3":
    print("Food Poisoning, Gastroenteritis, Cholera")
elif choice == "4":
    print("Dengue Fever, Chikungunya, Allergic Reaction")
else:
    print("Invalid choice. Please select between 1 and 4.")

print("\nThank you for using HealthCheck USSD Service. Stay healthy!")


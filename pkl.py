# import pickle

# # Load the pickle file
# with open("C:\Users\USER\Desktop\fraud_detection.zip\model_metadata.pkl") as file:
#     transaction_features = pickle.load(file)

# print(transaction_features)



import pickle

# Specify the path to your pickle file
file_path = 'C:/Users/USER/Desktop/fraud_detection.zip/scaler.pkl'

# Open and load the pickle file
try:
    with open(file_path, 'rb') as file:
        data = pickle.load(file)
    
    # Print or work with the loaded data
    print(data)
    
    # If the data is a dictionary, list, etc., you can access its elements
    # Example: if data is a dictionary
    if isinstance(data, dict):
        for key, value in data.items():
            print(f"{key}: {value}")
    elif isinstance(data, list):
        print("List elements:", data)
    else:
        print("Data type:", type(data))

except FileNotFoundError:
    print(f"Error: The file {file_path} was not found.")
except pickle.UnpicklingError:
    print("Error: The file could not be unpickled. It may be corrupted or not a valid pickle file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
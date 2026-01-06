import json
#cleaning data
def clean_data(data):
    #remove user with missing users
    data["users"] = [users for users in data["users"] if users["name"].strip()]
    
    #remove duplicate friends
    for user in data["users"]:
        user["friends"] = list(set(user["friends"]))
        
        
    #remove inactive users
    data["users"] = [user for user in data["users"] if user["friends"] or user["liked_pages"]] 

    #remove duplicate pages
    
    unique_pages = {}
    for page in data["pages"]:
        unique_pages[page["id"]] =page
    data["pages"] = list(unique_pages.values())   
    
    
    return data

 
# Load, clean, and display the cleaned data
data = json.load(open("codebook_data.json"))
data = clean_data(data)
json.dump(data, open("cleaned_codebook_data.json", "w"), indent=4)
print("Data cleaned successfully!")
capitals ={
    "France": "Paris",
    "Germany": "Berlin"
}

travel_log2 = {
    "France": ["Paris", "Lille", "Dijon"],
    "Germany":["Stuttgart", "Berlin"],
}

travel_log = {
    "France": {
        "Cities_visited": ["Paris", "Lille", "Dijon"],
        "Total_visits": 12
    },
    "Germany": {
        "Cities_visited": ["Stuttgart", "Berlin"],
        "Total_visits": 5
    } ,
}

# print an item from a list inside a dictionary
print(travel_log2["France"][1]) # Lille

nested_list = ["A", "B", ["C", "D"]]

# print an item from a list inside a list
print(nested_list[2][1]) # D 

# print an item from a list inside a dictionary inside a dictionary 
print(travel_log["Germany"]["Cities_visited"][0])


starting_dictionary = {
    "a": 9,
    "b": 8,
}

final_dictionary = {
    "a": 9,
    "b": 8,
    "c": 7,
}

# add an item and change content of dictionary
starting_dictionary["c"] = 7
final_dictionary = starting_dictionary

print(final_dictionary)


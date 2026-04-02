colors = ["Red", "Green", "Blue", "Yellow"]

neighbors = {
    "Adilabad": ["Nirmal", "Komaram Bheem"],
    "Komaram Bheem": ["Adilabad", "Nirmal", "Mancherial"],
    "Mancherial": ["Komaram Bheem", "Nirmal", "Peddapalli"],
    "Nirmal": ["Adilabad", "Komaram Bheem", "Mancherial", "Nizamabad"],
    "Nizamabad": ["Nirmal", "Kamareddy", "Jagitial"],
    "Jagitial": ["Nizamabad", "Peddapalli", "Rajanna"],
    "Peddapalli": ["Mancherial", "Jagitial", "Karimnagar"],
    "Karimnagar": ["Peddapalli", "Rajanna", "Siddipet"],
    "Rajanna": ["Jagitial", "Karimnagar"],
    "Kamareddy": ["Nizamabad", "Medak"],
    "Medak": ["Kamareddy", "Sangareddy", "Siddipet"],
    "Sangareddy": ["Medak", "Vikarabad", "Hyderabad"],
    "Siddipet": ["Medak", "Karimnagar", "Jangaon"],
    "Jangaon": ["Siddipet", "Warangal"],
    "Warangal": ["Jangaon", "Hanamkonda", "Mahabubabad"],
    "Hanamkonda": ["Warangal"],
    "Mahabubabad": ["Warangal", "Khammam"],
    "Khammam": ["Mahabubabad", "Bhadradri"],
    "Bhadradri": ["Khammam"],
    "Vikarabad": ["Sangareddy", "Mahabubnagar"],
    "Hyderabad": ["Sangareddy", "Medchal"],
    "Medchal": ["Hyderabad", "Rangareddy"],
    "Rangareddy": ["Medchal", "Mahabubnagar"],
    "Mahabubnagar": ["Rangareddy", "Vikarabad", "Nagarkurnool"],
    "Nagarkurnool": ["Mahabubnagar", "Wanaparthy"],
    "Wanaparthy": ["Nagarkurnool", "Jogulamba"],
    "Jogulamba": ["Wanaparthy", "Narayanpet"],
    "Narayanpet": ["Jogulamba"],
    "Mulugu": ["Warangal"],
    "Jayashankar": ["Mulugu"],
    "Yadadri": ["Nalgonda"],
    "Nalgonda": ["Yadadri", "Suryapet"],
    "Suryapet": ["Nalgonda"]
}

def is_valid(district, color, assignment):
    for neighbor in neighbors.get(district, []):
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(assignment):
    if len(assignment) == len(neighbors):
        return assignment

    unassigned = [d for d in neighbors if d not in assignment]
    district = unassigned[0]

    for color in colors:
        if is_valid(district, color, assignment):
            assignment[district] = color
            result = backtrack(assignment)
            if result:
                return result
            del assignment[district]

    return None

solution = backtrack({})

if solution:
    for district in sorted(solution):
        print(district, ":", solution[district])
else:
    print("No solution found")
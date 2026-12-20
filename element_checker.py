from pyscript import document

# Element information database
elements = {
    "1": ["Hydrogen", "H", "1.008", "Nonmetal"],
    "2": ["Helium", "He", "4.0026", "Noble Gas"],
    "3": ["Lithium", "Li", "6.94", "Alkali Metal"],
    "4": ["Beryllium", "Be", "9.0122", "Alkaline Earth Metal"],
    "5": ["Boron", "B", "10.81", "Metalloid"],
    "6": ["Carbon", "C", "12.011", "Nonmetal"],
    "7": ["Nitrogen", "N", "14.007", "Nonmetal"],
    "8": ["Oxygen", "O", "15.999", "Nonmetal"],
    "9": ["Fluorine", "F", "18.998", "Halogen"],
    "10": ["Neon", "Ne", "20.180", "Noble Gas"],
    "11": ["Sodium", "Na", "22.990", "Alkali Metal"],
    "12": ["Magnesium", "Mg", "24.305", "Alkaline Earth Metal"],
    "13": ["Aluminum", "Al", "26.982", "Post-transition Metal"],
    "14": ["Silicon", "Si", "28.085", "Metalloid"],
    "15": ["Phosphorus", "P", "30.974", "Nonmetal"],
    "16": ["Sulfur", "S", "32.06", "Nonmetal"],
    "17": ["Chlorine", "Cl", "35.45", "Halogen"],
    "18": ["Argon", "Ar", "39.948", "Noble Gas"],
    "19": ["Potassium", "K", "39.098", "Alkali Metal"],
    "20": ["Calcium", "Ca", "40.078", "Alkaline Earth Metal"],
    "26": ["Iron", "Fe", "55.845", "Transition Metal"],
    "29": ["Copper", "Cu", "63.546", "Transition Metal"],
    "47": ["Silver", "Ag", "107.868", "Transition Metal"],
    "79": ["Gold", "Au", "196.967", "Transition Metal"],
    "80": ["Mercury", "Hg", "200.592", "Transition Metal"],
    "82": ["Lead", "Pb", "207.2", "Post-transition Metal"]
}

# Element names and symbols
aliases = {
    "hydrogen": "1", "h": "1",
    "helium": "2", "he": "2",
    "lithium": "3", "li": "3",
    "beryllium": "4", "be": "4",
    "boron": "5", "b": "5",
    "carbon": "6", "c": "6",
    "nitrogen": "7", "n": "7",
    "oxygen": "8", "o": "8",
    "fluorine": "9", "f": "9",
    "neon": "10", "ne": "10",
    "sodium": "11", "na": "11",
    "magnesium": "12", "mg": "12",
    "aluminum": "13", "al": "13",
    "silicon": "14", "si": "14",
    "phosphorus": "15", "p": "15",
    "sulfur": "16", "s": "16",
    "chlorine": "17", "cl": "17",
    "argon": "18", "ar": "18",
    "potassium": "19", "k": "19",
    "calcium": "20", "ca": "20",
    "iron": "26", "fe": "26",
    "copper": "29", "cu": "29",
    "silver": "47", "ag": "47",
    "gold": "79", "au": "79",
    "mercury": "80", "hg": "80",
    "lead": "82", "pb": "82"
}


# Check the entered element
def check_element(event):

    search_value = document.getElementById(
        "element_input"
    ).value.strip().lower()

    result = document.getElementById("result")

    # Find the element using its name, symbol, or number
    atomic_number = aliases.get(search_value, search_value)

    element = elements.get(atomic_number)

    # Display the element information
    if element:
        result.innerHTML = (
            '<div class="result-heading">'
            'ELEMENT INFORMATION'
            '</div>'
            f'<div class="element-symbol">{element[1]}</div>'
            f'<b>Element Name:</b> {element[0]}<br>'
            f'<b>Symbol:</b> {element[1]}<br>'
            f'<b>Atomic Number:</b> {atomic_number}<br>'
            f'<b>Atomic Mass:</b> {element[2]}<br>'
            f'<b>Category:</b> {element[3]}'
        )

    else:
        result.innerHTML = (
            '<div class="result-heading">'
            'ELEMENT NOT FOUND'
            '</div>'
            'Please enter a valid element name, '
            'symbol, or atomic number from the database.'
        )

    # Clear the input field
    document.getElementById("element_input").value = ""

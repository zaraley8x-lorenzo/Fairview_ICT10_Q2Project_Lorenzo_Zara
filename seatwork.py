
from pyscript import document

# Predefined club members from Grades 7 to 10
club_members = [
    "Ennessa Grey",
    "Elias Reveen",
    "Tiarn",
    "Belladonna Fierosa",
    "Rosa Sylvette",
    "Arlette Ven",
    "Xui Lin",
    "Xander Lin",
    "Mireille Rosafiere",
    "Lilura Minamoto",
    "Jonathan Timothy",
    "Aiden Aoyagi"
]


# Function to verify club membership
def check_candidate(event):

    # Get the first and last name
    first_name = document.getElementById("first_name").value
    last_name = document.getElementById("last_name").value

    # Combine the names into one full name
    full_name = first_name.strip().title() + " " + last_name.strip().title()

    # Check whether the name is in the list
    is_member = full_name in club_members

    # Messages for membership results
    messages = {
        True: f"Congratulations {full_name}! You are now part of the ICT club.",
        False: f"Sorry {full_name}, your name is not on the list."
    }

    # Display the verification result
    document.getElementById("result").innerText = messages[is_member]
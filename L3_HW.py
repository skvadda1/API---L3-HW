import requests

def NBA():
    url = "https://api.balldontlie.io/v1/players"
    
    headers = {
        "Authorization": "418ecae8-6259-4623-b3c4-dda638adb08c"
    }
    try:
        response = requests.get(url, headers=headers)
        print(f"STATUS CODE: {response.status_code}")
        if response.status_code == 200:
            nba_data = response.json()
            print(f"FULL JSON RESPONSE: {nba_data}")
            players = nba_data.get("data", [])
            if not players:
                return "NO PLAYER DATA FOUND"
            output = ""
            for player in players:
                output += "\n-----------------------------\n"
                output += f"ID: {player.get('id', 'N/A')}\n"
                output += f"Name: {player.get('first_name', 'N/A')} {player.get('last_name', 'N/A')}\n"
                output += f"Position: {player.get('position', 'N/A')}\n"
                output += f"Height: {player.get('height', 'N/A')}\n"
                output += f"Weight: {player.get('weight', 'N/A')}\n"
                team = player.get("team", {})
                output += f"Team: {team.get('full_name', 'N/A')}\n"
                output += f"Conference: {team.get('conference', 'N/A')}\n"
                output += f"Division: {team.get('division', 'N/A')}\n"
                output += f"Draft Year: {player.get('draft_year', 'N/A')}\n"
                output += f"Draft Round: {player.get('draft_round', 'N/A')}\n"
                output += f"Draft Number: {player.get('draft_number', 'N/A')}\n"
                output += f"College: {player.get('college', 'N/A')}\n"
                output += f"Country: {player.get('country', 'N/A')}\n"
                output += "-----------------------------\n"
            return f"Here are some NBA players:\n{output}"
        else:
            return f"FAILED TO FETCH NBA DATA (STATUS: {response.status_code})"
    except Exception as e:
        return f"Error: {e}"


def main():
    print("Welcome to the NBA database.")
    while True:
        user_input = input("Press Enter to get some NBA stats or type 'q' or 'exit' to leave the application.")
        if user_input in ("q", "exit"):
            print("Thank you for using the NBA database! \n \n \n \n Powered by balldontlie API")
            break
        nba_info = NBA()
        print(nba_info)


if __name__ == "__main__":
    main()
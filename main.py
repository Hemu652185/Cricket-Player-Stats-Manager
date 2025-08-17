# --------------------------------------------
# Cricket Player Stats Manager
# --------------------------------------------
# Author: KILLO HEMANTH
# Description:
#   A simple project to manage cricket player statistics.
#   Demonstrates use of Python data types, lists, dictionaries,
#   functions, and classes.
# --------------------------------------------

class Player:
    """A class to represent a cricket player"""

    def __init__(self, name, age, teams, formats, is_active=True):
        """
        Initialize the player attributes
        :param name: str - player's name
        :param age: int - player's age
        :param teams: list - teams the player has represented
        :param formats: dict - stats in different cricket formats
        :param is_active: bool - whether player is active
        """
        self.name = name
        self.age = age
        self.teams = teams
        self.formats = formats
        self.is_active = is_active

    def display_info(self):
        """Display player information in a clean format"""
        print("\n----------------------------")
        print(f"Player Name : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Teams       : {', '.join(self.teams)}")
        print(f"Active      : {'Yes' if self.is_active else 'No'}")
        print("------ Stats by Format ------")
        for fmt, stats in self.formats.items():
            print(f"{fmt} - Matches: {stats['matches']}, Runs: {stats['runs']}, Avg: {stats['average']}")
        print("----------------------------\n")




def add_sample_players():
    """Create some sample players"""
    p1 = Player(
        name="Virat Kohli",
        age=36,
        teams=["India", "RCB"],
        formats={
            "Test": {"matches": 111, "runs": 8676, "average": 49.3},
            "ODI": {"matches": 292, "runs": 13848, "average": 58.1},
            "T20": {"matches": 115, "runs": 4008, "average": 52.7}
        },
        is_active=True
    )

    p2 = Player(
        name="MS Dhoni",
        age=43,
        teams=["India", "CSK"],
        formats={
            "Test": {"matches": 90, "runs": 4876, "average": 38.1},
            "ODI": {"matches": 350, "runs": 10773, "average": 50.6},
            "T20": {"matches": 98, "runs": 1617, "average": 37.6}
        },
        is_active=False
    )

    return [p1, p2]


def search_player(players, name):
    """Search for a player by name"""
    for player in players:
        if player.name.lower() == name.lower():
            return player
    return None



def main():
    print("===== Cricket Player Stats Manager =====")

    players = add_sample_players()

    while True:
        print("\nMenu:")
        print("1. Display All Players")
        print("2. Search Player by Name")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            for p in players:
                p.display_info()

        elif choice == "2":
            name = input("Enter player name to search: ")
            player = search_player(players, name)
            if player:
                player.display_info()
            else:
                print("Player not found!")

        elif choice == "3":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()

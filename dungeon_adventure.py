import random

def main():
    def setup_player():
        """
        Prompts the user to create their player profile.

        Returns:
            dict: A dictionary containing player stats with the following keys:
                - "name" (str): Player's name (entered by user)
                - "health" (int): Starting health, set to 10
                - "inventory" (list): Starts as an empty list
        Example:
            >>> setup_player()
            Enter your name: Ailene
            {'name': 'Ailene', 'health': 10, 'inventory': []}
        """
        # TODO: Ask the user for their name using input()
        name = input("What is your name?\n")
        # TODO: Initialize a dictionary with keys: "name", "health", and "inventory"
        my_dictionary = {
            "name": name,
            "health": 10,
            "inventory": []
        }
        # TODO: Return the dictionary
        return my_dictionary


    def create_treasures():
        """
        Creates a dictionary of treasures, where each treasure has a value.

        Returns:
            dict: Example:
                {
                    "gold coin": 5,
                    "ruby": 10,
                    "ancient scroll": 7,
                    "emerald": 9,
                    "silver ring": 4
                }
        Tip:
            You can customize treasures or randomize the values using random.randint(3, 12).
        """
        # TODO: Create a dictionary of treasure names and integer values
        my_dictionary = {
            "gold coin": 5,
            "diamond": 20,
            "broadsword": 50,
            "wizard staff": 75,
            "bread": 3
            }
        # TODO: Return the dictionary
        return my_dictionary


    def display_options(room_number):
        """
        Displays available options for the player in the current room.

        Args:
            room_number (int): The current room number.

        Output Example:
            You are in room 3.
            What would you like to do?
            1. Search for treasure
            2. Move to next room
            3. Check health and inventory
            4. Quit the game
        """
        # TODO: Print the room number and the 4 menu options listed above
        print(f"You are in room {room_number}.")
        print("What would you like to do?")
        print("1. Search for treasure")
        print("2. Move to next room")
        print("3. Check health and inventory")
        print("4. Quit the game")

    def search_room(player, treasures):
        """
        Simulates searching the current room.

        If the outcome is 'treasure', the player gains an item from treasures.
        If the outcome is 'trap', the player loses 2 health points.

        Args:
            player (dict): The player's current stats.
            treasures (dict): Dictionary of available treasures.

        Behavior:
            - Randomly choose outcome = "treasure" or "trap"
            - If treasure: choose a random treasure, add to player's inventory,
              and print what was found.
            - If trap: subtract 2 from player's health and print a warning.
        """
        # TODO: Randomly assign outcome = random.choice(["treasure", "trap"])
        outcome = random.choice(["treasure", "trap"])
        # TODO: Write an if/else to handle treasure vs trap outcomes
        if outcome == "treasure":
            treasure_name = random.choice(list(treasures.keys()))
            player['inventory'].append(treasure_name)
            print(f"You found: {treasure_name} (+{treasures[treasure_name]} value)")
        elif outcome == "trap":
            trap_damage = random.randint(1,10)
            player['health'] -= trap_damage
            print(f"You triggered a trap and took {trap_damage}. Health: {player['health']}")       
        else:
            print("Nothing happens.")
        if player['health'] <= 0:
            print("You died!")
            return True
        return False
        # TODO: Update player dictionary accordingly
        # TODO: Print messages describing what happened


    def check_status(player):
        """
        Displays the player’s current health and inventory.

        Args:
            player (dict): Player stats including health and inventory.

        Example Output:
            Health: 8
            Inventory: ruby, gold coin
        or:
            Health: 10
            Inventory: You have no items yet.
        """
        # TODO: Print player health
        print(player['health'])
        # TODO: If the inventory list is not empty, print items joined by commas
        if player['inventory']:
            print(f"Inventory: {','.join(player['inventory'])}")
        else:
            print("Inventory: You have no items yet.")
        # TODO: Otherwise print “You have no items yet.”


    def end_game(player, treasures):
        """
        Ends the game and displays a summary.

        Args:
            player (dict): Player stats.
            treasures (dict): Treasure dictionary for item value lookup.

        Output:
            Prints player’s final health, inventory contents, and total score value.
        """
        # TODO: Calculate total score by summing the value of collected treasures
        total_score = 0
        for treasure in player["inventory"]:
            value = treasures[treasure]
            total_score += value
                         
        # TODO: Print final health, items, and total value
        print(f"Final Health: {player['health']}")
        if player["inventory"]:
            print(f"Inventory contents(total value = {total_score}): ")
            inventory_contents = ", ".join(player["inventory"])
            print(inventory_contents)
        else:
            print("You are destitute")
        print("Game Over! Thanks for playing!")
                  
        # TODO: End with a message like "Game Over! Thanks for playing."


    def run_game_loop(player, treasures):
        """
        Main game loop that manages the rooms and player decisions.

        Args:
            player (dict): Player stats.
            treasures (dict): Treasure dictionary.

        Flow:
            - There are 5 rooms (use for loop range(1, 6))
            - Inside each room, use a while loop for player actions:
                1. Search room
                2. Move to next room
                3. Check status
                4. Quit
            - Health below 1 ends the game early.
        """
        # TODO: Loop through 5 rooms (1–5)
        for room in range(1,6):
            if player["health"] <= 0:
                print("You died a gruesome death!")
                end_game(player, treasures)
                return
            while True:
                display_options(room)
                player_input = input()
                if player_input == "1":
                    died = search_room(player, treasures)
                    if died:
                        end_game(player, treasures)
                        return
                    search_room(player, treasures)
                elif player_input == "2":
                    break
                elif player_input == "3":
                    check_status(player)
                elif player_input == "4":
                    end_game(player, treasures)
                    return
                else:
                    print("The option you have chosen is not valid")

                    

        # TODO: Inside each room, prompt player choice using input()
        # TODO: Use if/elif to handle each choice (1–4)
        # TODO: Break or return appropriately when player quits or dies
        # TODO: Call end_game() after all rooms are explored
        


    # -----------------------------------------------------
    # GAME ENTRY POINT (Leave this section unchanged)
    # -----------------------------------------------------
    player = setup_player()
    treasures = create_treasures()
    run_game_loop(player, treasures)

if __name__ == "__main__":
    main()


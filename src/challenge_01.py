from county import County

"""
Filename: challenge01.py
Author: Andrias Zelele
Date: 2026-01-27
Description:
    A console-based Python program that loads Montana county data from a CSV file
    and allows users to search for a county and/or county seat using a license
    plate prefix. The program provides a menu-driven interface with input
    validation and demonstrates basic file I/O and object-oriented programming.
"""
class Challenge01:
    """
    Challenge01
    -----------
    A console-based program that allows users to search Montana counties
    using a license plate prefix. The program can display the county name,
    county seat (city), or both based on user selection.
    """

    # Path to the CSV file containing Montana county data
    STORIES_FILE = "doc/MontanaCounties.csv"

    def __init__(self):
        """
        Initializes the Challenge01 object.
        Creates an empty list to store County objects.
        """
        self.county_arr = []

    def load_data(self, file_path):
        """
        Loads county data from a CSV file and stores it as County objects.

        Each row in the CSV file is expected to contain:
        county name, county seat (city), and license plate prefix.
        """
        try:
            # Open the CSV file for reading
            with open(file_path, 'r', encoding='utf-8') as file:
                # Skip the header line
                next(file, None)

                # Read each remaining line in the file
                for line in file:
                    # Remove whitespace and split the line by commas
                    single_line = line.strip().split(",")

                    # Ensure the line contains exactly three values
                    if len(single_line) == 3:
                        name, city, prefix = single_line
                        # Create a County object and add it to the list
                        self.county_arr.append(County(name, city, prefix))

        # Handle missing file error
        except FileNotFoundError:
            print(f"Error: The file '{file_path}' was not found.")
        # Handle any other unexpected errors
        except Exception as e:
            print(f"An error occurred: {e}")

    def intro(self):
        """
        Displays the program menu and prompts the user for a selection.

        Returns:
            int: The user's selected menu option (1–4)
        """
        print("*******************************************************************************************************")
        print("******************************** WELCOME TO THE CHALLENGE 01 ******************************************")
        print("*******************************************************************************************************")
        print("Where you can search and find your County and County Seat(city) based on your license Plate Prefix!!!")
        print("First, Which option would you like to use?(choose a number from 1-4)")
        print(" 1. Display County name")
        print(" 2. Display County Seat(city) name")
        print(" 3. Display both County and County Seat(city) names")
        print(" 4. Quit Program")

        # Continuously prompt the user until a valid menu option is entered
        while True:
            ask_user = input("")
            if ask_user.strip() == "1":
                request = 1
                break
            elif ask_user.strip() == "2":
                request = 2
                break
            elif ask_user.strip() == "3":
                request = 3
                break
            elif ask_user.strip() == "4":
                request = 4
                break
            else:
                print("Please enter a number from 1-4!!!")

        return request

    def run_program(self):
        """
        Runs the main program loop.
        Loads data, displays the menu, and processes user input.
        """
        # Load county data from the CSV file
        self.load_data(Challenge01.STORIES_FILE)

        check_in = True
        while check_in:
            # Display the menu and get user selection
            double_check = self.intro()

            # Exit the program if the user chooses option 4
            if double_check == 4:
                print("Thank you for not using this program!")
                check_in = False
                break

            # Option 1: Display county name
            elif double_check == 1:
                while True:
                    ask_user_prefix = input("Please enter your Lisense plate's prefix(or '0(zero)' to go back): ")

                    # Check if input is numeric
                    if ask_user_prefix.strip().isdigit():
                        ask_user_prefix = int(ask_user_prefix.strip())

                        # Validate prefix range
                        if ask_user_prefix > 56:
                            print("There are only 56 counties sir, Please Enter a valid number!!")
                        elif ask_user_prefix == 0:
                            print("Going back ...")
                            break
                        else:
                            if self.search_county_by_prefix(str(ask_user_prefix)) is not None:
                                # Search for county and display county name
                                print(
                                    f" Lisense plate's prefix : {ask_user_prefix} \n"
                                    f" County name : {self.search_county_by_prefix(str(ask_user_prefix)).get_name()} "
                                )
                            else:
                                print(f" Lisense plate's prefix : {ask_user_prefix} has not County in this Data")
                    else:
                        print("Please enter a NUMBER between 0-57!!!")

            # Option 2: Display county seat (city) name
            elif double_check == 2:
                while True:
                    ask_user_prefix = input("Please enter your Lisense plate's prefix(or '0(zero)' to go back): ")

                    # Check if input is numeric
                    if ask_user_prefix.strip().isdigit():
                        ask_user_prefix = int(ask_user_prefix.strip())

                        # Validate prefix range
                        if ask_user_prefix > 56:
                            print("There are only 56 counties sir, Please Enter a valid number!!")
                        elif ask_user_prefix == 0:
                            print("Going back ...")
                            break
                        else:
                            if self.search_county_by_prefix(str(ask_user_prefix)) is not None:
                                # Search for county and display county seat name
                                print(
                                    f" Lisense plate's prefix : {ask_user_prefix} \n"
                                    f" County seat name : {self.search_county_by_prefix(str(ask_user_prefix)).get_city()} "
                                )
                            else:
                                print(f" Lisense plate's prefix : {ask_user_prefix} has not County in this Data")
                    else:
                        print("Please enter a NUMBER between 0-57!!!")

            # Option 3: Display both county name and county seat name
            elif double_check == 3:
                while True:
                    ask_user_prefix = input("Please enter your Lisense plate's prefix(or '0(zero)' to go back): ")

                    # Check if input is numeric
                    if ask_user_prefix.strip().isdigit():
                        ask_user_prefix = int(ask_user_prefix.strip())

                        # Validate prefix range
                        if ask_user_prefix > 56:
                            print("There are only 56 counties sir, Please Enter a valid number!!")
                        elif ask_user_prefix == 0:
                            print("Going back ...")
                            break
                        else:
                            if self.search_county_by_prefix(str(ask_user_prefix)) is not None:
                                # Search for county and display both values
                                print(
                                    f" Lisense plate's prefix : {ask_user_prefix} \n"
                                    f" County name : {self.search_county_by_prefix(str(ask_user_prefix)).get_name()} \n"
                                    f" County seat name: {self.search_county_by_prefix(str(ask_user_prefix)).get_city()}"
                                )
                            else:
                                print(f" Lisense plate's prefix : {ask_user_prefix} has not County in this Data")
                    else:
                        print("Please enter a NUMBER between 0-57!!!")

    def search_county_by_prefix(self, prefix):
        """
        Searches for a county using the license plate prefix.

        Args:
            prefix (str): License plate prefix

        Returns:
            County: The matching County object if found, otherwise None
        """
        for county in self.county_arr:
            if county.prefix == prefix:
                return county
        return None


# Program entry point
if __name__ == '__main__':
    challenge01 = Challenge01()
    challenge01.run_program()
